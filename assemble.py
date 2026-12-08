from pypdf import PdfReader, PdfWriter
from pypdf.generic import NameObject
from pathlib import Path
from sys import argv
files=[('review','Literature and experimental findings',4),('three','Three-pass error bound and optimal order',6),('full','The three-pass leading constant',8),('separation','Certificate for coprimality',2),('yu','Periodic catalogues and mixed exceptions',3),('worst','Worst-case exponent for a pass budget',7)]
supplement = len(argv)>2 and argv[2]=='supplement'
if supplement:
    files=[('audit','Audit findings and scope',2),('threshold','A uniform sign bound for large gaps',3),
           ('cycles','Two families from complete cycles',4),('g3','All decreasing triples with g = 3',4),
           ('g4','Two cases with g = 4',2),('fixed','The fixed-gap limit and a finite cutoff',2),
           ('infinite','One infinite sequence for almost all lengths',2),
           ('nonattainment','Two sorted chains and nonattainment',2)]
w=PdfWriter()
w.add_metadata({'/Title':'Shellsort conjectures | Literature, proof drafts and a paired experiment','/Author':'Research draft for independent review'})
if supplement:
    w.add_metadata({'/Title':'Shellsort | Three-pass audit and further results'})
for stem,title,count in files:
    r=PdfReader(Path('notes',stem+'.pdf'))
    assert len(r.pages)==count
    start=len(w.pages)
    names=r.named_destinations
    for page in r.pages:
        for link in page.get('/Annots',[]):
            a=link.get_object().get('/A')
            if a and a.get('/S')=='/GoTo' and isinstance(a['/D'],str):
                a[NameObject('/D')]=names[a['/D']].dest_array
    w.append(r,import_outline=False)
    mark=w.add_outline_item(title,start)
    if stem=='review':
        w.add_outline_item('Average-case literature',1,parent=mark)
        w.add_outline_item('Restrictions and worst-case literature',2,parent=mark)
        w.add_outline_item('Paired experiment with 644 and 701',3,parent=mark)
    if stem=='full':w.add_outline_item('Noncoprime triples',start+5,parent=mark)
    if stem=='worst':w.add_outline_item('Deterministic construction',start+5,parent=mark)
path=argv[1] if len(argv)>1 else 'shellsort.pdf'
w.write(path)
r=PdfReader(path)
assert len(r.pages)==sum(f[2] for f in files)
links=0
for page in r.pages:
    for ref in page.get('/Annots',[]):
        a=ref.get_object().get('/A')
        if a and a.get('/S')=='/GoTo':
            assert r.get_page_number(a['/D'][0].get_object()) is not None
            links+=1
print(len(r.pages),'pages and',links,'internal links verified')
