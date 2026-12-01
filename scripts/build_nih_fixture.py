"""Original synthetic NIH-shaped metadata, not patient/release data."""
import argparse,csv
from pathlib import Path

def build(root):
    root.mkdir(parents=True,exist_ok=True)
    with (root/'metadata.csv').open('w',newline='') as stream:
        writer=csv.writer(stream,lineterminator='\n')
        writer.writerow(['Image Index','Finding Labels','Follow-up #','Patient ID','View Position'])
        writer.writerows([['fixture-a.png','No Finding',0,1,'PA'],['fixture-b.png','Effusion|Mass',1,2,'AP'],['fixture-c.png','',0,3,'PA']])
    (root/'train_val.txt').write_text('fixture-a.png\nfixture-b.png\n')
    (root/'test.txt').write_text('fixture-c.png\n')
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('output',type=Path);build(p.parse_args().output)
