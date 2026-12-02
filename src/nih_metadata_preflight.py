"""Local NIH metadata/split preflight; no image download or manifest adaptation."""
import argparse
from collections import defaultdict
import csv
import hashlib
import io
import json
from pathlib import Path
import re

COLUMNS=('Image Index','Finding Labels','Follow-up #','Patient ID','View Position')
FINDINGS={'Atelectasis','Cardiomegaly','Effusion','Infiltration','Mass','Nodule','Pneumonia','Pneumothorax','Consolidation','Edema','Emphysema','Fibrosis','Pleural_Thickening','Hernia','No Finding'}
IMAGE=re.compile(r'[A-Za-z0-9][A-Za-z0-9_.-]*\.png\Z')

def digest(raw):return hashlib.sha256(raw).hexdigest()

def read_partition(path):
    raw=Path(path).read_bytes();names=raw.decode('utf-8-sig').splitlines()
    if not names or any(not IMAGE.fullmatch(v) for v in names) or len(set(names))!=len(names):
        raise ValueError('Unique nonempty PNG basenames required in split list')
    return set(names),digest(raw)

def audit(metadata,train_val,test):
    raw=Path(metadata).read_bytes();reader=csv.DictReader(io.StringIO(raw.decode('utf-8-sig'),newline=''))
    headers=reader.fieldnames
    if not headers or len(set(headers))!=len(headers) or not set(COLUMNS)<=set(headers):
        raise ValueError('Unique headers with documented NIH column subset required')
    rows=list(reader)
    if not rows:raise ValueError('Metadata rows required')
    train,train_hash=read_partition(train_val);held,test_hash=read_partition(test)
    issues=[];images=defaultdict(list);patients=defaultdict(list);missing_labels=0
    def issue(code,indices):issues.append(dict(code=code,rows=sorted(set(indices))))
    for number,row in enumerate(rows,2):
        if set(row)!=set(headers) or any(not isinstance(row.get(key),str) for key in headers) or any(row[key]!=row[key].strip() for key in COLUMNS):
            issue('malformed_metadata_row',[number]);continue
        name=row['Image Index'];patient=row['Patient ID'];follow=row['Follow-up #']
        if not IMAGE.fullmatch(name) or not re.fullmatch(r'[0-9]{1,19}',patient) or not re.fullmatch(r'[0-9]{1,19}',follow):
            issue('invalid_image_patient_or_followup',[number]);continue
        images[name].append(number)
        memberships=[group for group,names in [('train_val',train),('test',held)] if name in names]
        if len(memberships)!=1:issue('image_missing_or_overlapping_partition',[number])
        for group in memberships:patients[str(int(patient))].append((number,group))
        tokens=row['Finding Labels'].split('|') if row['Finding Labels'] else []
        if not tokens:missing_labels+=1
        if any(token not in FINDINGS for token in tokens) or len(set(tokens))!=len(tokens):issue('unsupported_or_duplicate_finding_token',[number])
        if 'No Finding' in tokens and len(tokens)>1:issue('no_finding_conflicts_with_finding',[number])
        if row['View Position'] not in ('AP','PA'):issue('unsupported_frontal_view',[number])
    for indices in images.values():
        if len(indices)>1:issue('duplicate_metadata_image',indices)
    for records in patients.values():
        if len({group for _,group in records})>1:issue('patient_cross_official_partition',[n for n,_ in records])
    # Only counts escape; source names and patient identifiers stay private.
    unknown=len((train|held)-set(images))
    if unknown:issue('split_list_image_missing_metadata',[])
    issues.sort(key=lambda v:(v['code'],v['rows']))
    return dict(schema_version=1,passed=not issues,metadata_rows=len(rows),missing_finding_rows=missing_labels,
                partition_counts=dict(train_val=len(train),test=len(held)),unmatched_split_entries=unknown,
                issues=issues,training_readiness='not_assessed',manifest_adapter='not_implemented',
                provenance=dict(metadata_sha256=digest(raw),train_val_sha256=train_hash,test_sha256=test_hash,validator_sha256=digest(Path(__file__).read_bytes())),
                limitations=['Documented NIH column subset only; exact downloaded release/schema/checksums are not certified.',
                             'Two official partitions only; no train/validation allocation or model fitting.',
                             'Follow-up number is not converted into a study ID.',
                             'Finding tokens are checked, not converted into clinical truth or missing-to-negative labels.',
                             'No image acquisition, checksum comparison, decoding, anonymization or clinical validation.'])

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('metadata',type=Path);p.add_argument('--train-val',required=True,type=Path);p.add_argument('--test',required=True,type=Path);a=p.parse_args()
    try:result=audit(a.metadata,a.train_val,a.test)
    except (OSError,ValueError):p.exit(2,'Invalid local metadata or split input; no identifiers are logged.\n')
    print(json.dumps(result,indent=2,sort_keys=True,allow_nan=False));return 0 if result['passed'] else 1
if __name__=='__main__':raise SystemExit(main())
