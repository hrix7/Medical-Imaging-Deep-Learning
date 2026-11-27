"""Identity boundary tests use only original geometric fixtures."""
import csv
import hashlib
import json
import subprocess
import sys
import pytest
from scripts.build_cxr_fixture import build
from src.cxr_manifest import COLUMNS, audit

@pytest.fixture
def dataset(tmp_path):
    build(tmp_path)
    return tmp_path

def mapped(root):
    return audit(root/'manifest.csv', root/'source.json', root, patient_map=root/'patient-map.json')

def alter(root, **changes):
    path=root/'patient-map.json'; value=json.loads(path.read_text())
    value['patients'].update(changes); path.write_text(json.dumps(value))

def test_aliases_expose_hidden_cross_split_patient(dataset):
    assert audit(dataset/'manifest.csv', dataset/'source.json', dataset)['passed']
    alter(dataset, **{'patient-1':'canonical-0'})
    report=mapped(dataset)
    assert not report['passed']
    assert {'code':'patient_id_cross_split_leakage','rows':[2,3]} in report['issues']
    assert report['patient_identity_mode']=='supplied_canonical_mapping'
    assert report['training_readiness']=='not_assessed'
    assert all(value not in json.dumps(report) for value in ('canonical-0','patient-0',str(dataset)))

def test_aliases_same_study_within_split_share_canonical_owner(dataset):
    path=dataset/'manifest.csv'
    with path.open() as stream: values=list(csv.DictReader(stream))
    values[1].update(split='train',study_id=values[0]['study_id'],label=values[0]['label'])
    with path.open('w',newline='') as stream:
        writer=csv.DictWriter(stream,fieldnames=COLUMNS);writer.writeheader();writer.writerows(values)
    alter(dataset, **{'patient-1':'canonical-0'})
    assert mapped(dataset)['passed']
    assert not audit(path,dataset/'source.json',dataset)['passed']

def test_optional_mapping_hash_determinism_and_nonmutation(dataset):
    before={p.name:p.read_bytes() for p in dataset.iterdir()}
    report=mapped(dataset)
    assert report['passed'] and report==mapped(dataset)
    assert report['provenance']['patient_mapping_sha256']==hashlib.sha256(before['patient-map.json']).hexdigest()
    plain=audit(dataset/'manifest.csv',dataset/'source.json',dataset)
    assert plain['provenance']['patient_mapping_sha256'] is None
    assert plain['patient_identity_mode']=='declared_ids'
    assert before=={p.name:p.read_bytes() for p in dataset.iterdir()}

@pytest.mark.parametrize('mapping',[
    [], {'schema_version':True,'patients':{}}, {'schema_version':2,'patients':{}},
    {'schema_version':1,'patients':{},'extra':1}, {'schema_version':1,'patients':[]},
    {'schema_version':1,'patients':{'patient-0':'canonical-0'}},
    {'schema_version':1,'patients':{'patient-0':'canonical-0','patient-1':'canonical-1','patient-2':'canonical-2','extra':'extra'}},
])
def test_schema_exact_coverage_rejected(dataset,mapping):
    (dataset/'patient-map.json').write_text(json.dumps(mapping))
    with pytest.raises(ValueError):mapped(dataset)

@pytest.mark.parametrize('value',[None,True,[],'',' private ','private/id'])
def test_invalid_canonical_identity_rejected(dataset,value):
    alter(dataset, **{'patient-0':value})
    with pytest.raises(ValueError):mapped(dataset)

@pytest.mark.parametrize('mapping',[
    {'patient-0':'patient-1','patient-1':'canonical-1','patient-2':'canonical-2'},
    {'patient-0':'patient-1','patient-1':'patient-0','patient-2':'canonical-2'},
])
def test_alias_chains_and_cycles_rejected(dataset,mapping):
    (dataset/'patient-map.json').write_text(json.dumps({'schema_version':1,'patients':mapping}))
    with pytest.raises(ValueError):mapped(dataset)

def test_duplicate_keys_cli_status_and_privacy(dataset):
    path=dataset/'patient-map.json'
    path.write_text('{"schema_version":1,"patients":{"secret-id":"a","secret-id":"b"}}')
    with pytest.raises(ValueError):mapped(dataset)
    command=[sys.executable,'-m','src.cxr_manifest',str(dataset/'manifest.csv'),'--source',str(dataset/'source.json'),'--data-root',str(dataset),'--patient-map',str(path)]
    result=subprocess.run(command,capture_output=True,text=True)
    assert result.returncode==2 and not result.stdout
    assert 'secret-id' not in result.stderr and str(dataset) not in result.stderr
    build(dataset)
    result=subprocess.run(command,capture_output=True,text=True)
    assert result.returncode==0 and json.loads(result.stdout)['passed']
    alter(dataset, **{'patient-2':'canonical-0'})
    result=subprocess.run(command,capture_output=True,text=True)
    assert result.returncode==1
    assert {'code':'patient_id_cross_split_leakage','rows':[2,4]} in json.loads(result.stdout)['issues']

def test_canonical_id_may_self_map(dataset):
    alter(dataset, **{'patient-0':'patient-0'})
    assert mapped(dataset)['passed']
