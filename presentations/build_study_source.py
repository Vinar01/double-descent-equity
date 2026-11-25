"""Parse the complete teaching manuscript into editable slide content.
Run from the project root after editing DOUBLE_DESCENT_STUDY_GUIDE.md.
"""
from pathlib import Path
import re,json
root=Path(__file__).resolve().parents[1]
text=(root/'DOUBLE_DESCENT_STUDY_GUIDE.md').read_text()
section=''
slides=[]
for block in re.split(r'(?=^## S\d{3} · )',text,flags=re.M):
    if not block.startswith('## S'):
        parts=re.findall(r'^# (Part .+)$',block,re.M)
        if parts: section=parts[-1]
        continue
    title=re.match(r'## (S\d{3}) · (.+)',block)
    fields=re.split(r'^### (On the slide|Teaching notes)\s*$',block,flags=re.M)
    assert len(fields)>=5,title[0]
    body=fields[2].strip()
    notes=fields[4].strip()
    # The next chapter heading terminates the lesson rather than entering its notes.
    nextparts=re.findall(r'^# (Part .+)$',notes,re.M)
    notes=re.split(r'^# Part ',notes,flags=re.M)[0].strip()
    src=[]
    if any(k in section for k in ['Paper A']): src=['A']
    elif 'Papers B' in section: src=['B','C']
    elif 'random Fourier' in section: src=['RF']
    elif 'benign spectra' in section: src=['BO','H']
    elif 'exact double' in section: src=['H']
    elif 'financial data' in section: src=['D']
    slides.append(dict(id=title[1],title=title[2],section=section,lines=body.splitlines(),notes=notes,sources=src))
    if nextparts: section=nextparts[-1]
assert len(slides)==162
assert all(s['notes'] and 2<=len(s['lines'])<=5 for s in slides)
refs={
'A':'Kelly, Malamud and Zhou (2024), The Virtue of Complexity in Return Prediction. Journal of Finance 79(1),459–503. https://doi.org/10.1111/jofi.13298',
'B':'Guo, Huang, Li and Yu (2026), (Mis)Understanding Benign Overfitting in Equity Return Prediction, arXiv v1. https://arxiv.org/html/2608.23761v1',
'C':'Buncic, Simplified: A Closer Look at the Virtue of Complexity in Return Prediction. Reviewed October2025 author slides and accessible extracts only. Latest March2026 full paper unread. https://www.danielbuncic.com/ https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5239006',
'H':'Hastie, Montanari, Rosset and Tibshirani, Surprises in High-Dimensional Ridgeless Least Squares. https://www.stat.berkeley.edu/~ryantibs/papers/ridgeless.pdf',
'BO':'Bartlett, Long, Lugosi and Tsigler, Benign Overfitting in Linear Regression. https://arxiv.org/html/1906.11300v2',
'RF':'Rahimi and Recht, Random Features for Large-Scale Kernel Machines. https://pages.cs.wisc.edu/~brecht/papers/07.rah.rec.nips.pdf',
'D':'Amit Goyal official data page. https://sites.google.com/view/agoyal145. Inspected PredictorData2025.xlsx. Full source audit: docs/source_audit.md.'}
# Full primary-source references remain in every slide's notes for offline study.
for s in slides:
    cited=set(s['sources'])|set(re.findall(r'\[(A|B|C|H|BO|RF|D)\]',s['notes']))
    s['notes_full']=s['section']+'\n\n'+s['notes']+'\n\nOn-slide equations and statements:\n'+'\n'.join(s['lines'])+'\n\nSources and evidence:\n'+'\n'.join(refs[k] for k in sorted(cited))+'\nProject evidence: DOUBLE_DESCENT_STUDY_GUIDE.md, PROJECT_WORK_AND_FINDINGS.md, docs/results.md, docs/synthetic_results.md, docs/source_audit.md and reports/research_report.md.\n\nStudy scope: original derivations and theorem summaries are distinguished in the teaching notes. No full latest Paper C audit or universal financial-alpha claim is implied.'
(root/'presentations/study_deck.json').write_text(json.dumps({'slides':slides,'references':refs},ensure_ascii=False,indent=2))
print({'slides':len(slides),'words':len(text.split()),'max_slide_chars':max(sum(map(len,s['lines'])) for s in slides)})
for s in slides:
 print(s['id'],s['title'])
