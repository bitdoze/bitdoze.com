from pathlib import Path
import re,sys,json
root=Path('/home/dragos/projects/bitdoze.com')
out={}
for fp in sorted((root/'docs/article-audit').glob('shard-*.md')):
    txt=fp.read_text(errors='replace')
    blocks=[]
    matches=list(re.finditer(r'^### ([A-Za-z0-9_-]+) \(backlog #(\d+)\)\s*\n([\s\S]*?)(?=^### [A-Za-z0-9_-]+ \(backlog #\d+\)|\Z)',txt,re.M))
    fields=['Verdict','Priority','Prior audit','Checked','Wrong/outdated','Missing','Fix needed']
    errs=[]
    for m in matches:
        body=m.group(3)
        missing=[f for f in fields if not re.search(r'^- '+re.escape(f)+r':',body,re.M)]
        if missing: errs.append(f"{m.group(1)} missing {missing}")
        blocks.append({'slug':m.group(1),'row':int(m.group(2)),'missing_fields':missing})
    rows=[b['row'] for b in blocks]
    dup=len(rows)-len(set(rows))
    cov=re.search(r'(\d+) of (\d+) posts checked; missing: ([^\n]+)',txt)
    verdicts=re.findall(r'^- Verdict: (\S+)',txt,re.M)
    priorities=re.findall(r'^- Priority: (\S+)',txt,re.M)
    out[fp.name]={
        'entries':len(blocks),'rows':rows,'duplicate_count':dup,
        'coverage':cov.group(0) if cov else None,
        'coverage_count':int(cov.group(1)) if cov else 0,
        'verdict_counts':{v:verdicts.count(v) for v in sorted(set(verdicts))},
        'priority_counts':{v:priorities.count(v) for v in sorted(set(priorities))},
        'field_errors':errs,
    }
print(json.dumps(out,indent=2))
