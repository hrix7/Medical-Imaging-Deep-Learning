import csv,json,subprocess,sys
from pathlib import Path
import pytest
from src.nih_metadata_preflight import audit,COLUMNS

@pytest.fixture
def files(tmp_path):
    rows=[['fixture-a.png','No Finding','0','1','PA'],['fixture-b.png','Effusion|Mass','1','2','AP'],['fixture-c.png','','0','3','PA']]
    def write(values):
        with (tmp_path/'metadata.csv').open('w',newline='') as f:
            w=csv.writer(f);w.writerow(COLUMNS);w.writerows(values)
    write(rows);(tmp_path/'train.txt').write_text('fixture-a.png\nfixture-b.png\n');(tmp_path/'test.txt').write_text('fixture-c.png\n')
    return tmp_path,rows,write

def run(root):return audit(root/'metadata.csv',root/'train.txt',root/'test.txt')
def codes(r):return {i['code'] for i in r['issues']}

def test_valid_original_fixture_and_determinism(files):
    root,_,_=files;before={p.name:p.read_bytes() for p in root.iterdir()};r=run(root)
    assert r==run(root) and r['passed'];assert r['missing_finding_rows']==1
    assert r['training_readiness']=='not_assessed' and r['manifest_adapter']=='not_implemented'
    assert before=={p.name:p.read_bytes() for p in root.iterdir()}

def test_declared_patient_partition_leakage_and_privacy(files):
    root,rows,write=files;rows[2][3]='0001';write(rows);r=run(root)
    assert {'code':'patient_cross_official_partition','rows':[2,4]} in r['issues']
    assert 'fixture-' not in json.dumps(r) and str(root) not in json.dumps(r)

@pytest.mark.parametrize('column,value,code',[(1,'No Finding|Mass','no_finding_conflicts_with_finding'),(1,'Mass|Mass','unsupported_or_duplicate_finding_token'),(1,'unreviewed','unsupported_or_duplicate_finding_token'),(0,'../secret.png','invalid_image_patient_or_followup'),(4,'LATERAL','unsupported_frontal_view')])
def test_native_metadata_contract(files,column,value,code):
    root,rows,write=files;rows[0][column]=value;write(rows);assert code in codes(run(root))

def test_official_list_overlap_missing_extra_and_duplicate(files):
    root,rows,write=files
    (root/'test.txt').write_text('fixture-a.png\nfixture-c.png\n');report=run(root);assert 'image_missing_or_overlapping_partition' in codes(report)
    assert all(len(i['rows'])==len(set(i['rows'])) for i in report['issues'])
    (root/'test.txt').write_text('extra.png\n');r=run(root);assert r['unmatched_split_entries']==1
    assert 'image_missing_or_overlapping_partition' in codes(r)
    (root/'test.txt').write_text('fixture-c.png\nfixture-c.png\n')
    with pytest.raises(ValueError):run(root)

def test_duplicate_images_and_invalid_headers(files):
    root,rows,write=files;write(rows+[rows[0]]);assert 'duplicate_metadata_image' in codes(run(root))
    (root/'metadata.csv').write_text('Image Index,Image Index\n')
    with pytest.raises(ValueError):run(root)

def test_cli_status_and_safe_errors(files):
    root,rows,write=files;command=[sys.executable,'-m','src.nih_metadata_preflight',str(root/'metadata.csv'),'--train-val',str(root/'train.txt'),'--test',str(root/'test.txt')]
    result=subprocess.run(command,capture_output=True,text=True);assert result.returncode==0
    rows[2][3]='1';write(rows);assert subprocess.run(command,capture_output=True).returncode==1
    (root/'test.txt').write_text('private/id.png\n');result=subprocess.run(command,capture_output=True,text=True)
    assert result.returncode==2 and not result.stdout and 'private' not in result.stderr


def test_truncated_optional_column_is_malformed(files):
    root,rows,write=files
    import csv
    from src.nih_metadata_preflight import COLUMNS
    with (root/'metadata.csv').open('w',newline='') as stream:
        writer=csv.writer(stream);writer.writerow(list(COLUMNS)+['Optional'])
        for row in rows:writer.writerow(row)
    assert 'malformed_metadata_row' in codes(run(root))
