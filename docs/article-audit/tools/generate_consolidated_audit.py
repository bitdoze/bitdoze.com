from pathlib import Path
import re,json,collections,datetime,sys
ROOT=Path('/home/dragos/projects/bitdoze.com')
AUD=ROOT/'docs/article-audit'
FIELDS=['Verdict','Priority','Prior audit','Checked','Wrong/outdated','Missing','Fix needed']

def shard_entries(fp):
    txt=fp.read_text(errors='replace')
    shard=int(fp.stem.split('-')[1])
    entries=[]
    for m in re.finditer(r'^### ([A-Za-z0-9_-]+) \(backlog #(\d+)\)\s*\n([\s\S]*?)(?=^### [A-Za-z0-9_-]+ \(backlog #\d+\)|\Z)',txt,re.M):
        slug,row,body=m.group(1),int(m.group(2)),m.group(3)
        body=re.split(r'\n\d+ of \d+ posts checked; missing:',body)[0].strip()
        e={'shard':shard,'slug':slug,'row':row,'raw_block':f"### {slug} (backlog #{row})\n{body}"}
        for label in FIELDS:
            key=label.lower().replace('/','_').replace(' ','_')
            mm=re.search(r'^- '+re.escape(label)+r':\s*([\s\S]*?)(?=^- (?:Verdict|Priority|Prior audit|Checked|Wrong/outdated|Missing|Fix needed):|\Z)',body,re.M)
            e[key]=mm.group(1).strip() if mm else None
        entries.append(e)
    return entries,txt

def one_line(s):
    return re.sub(r'\s+',' ',s or '').strip()

def esc(s):
    return one_line(s).replace('|','\\|')

def shorten(s,n=420):
    s=one_line(s)
    if len(s)<=n:return s
    cut=s[:n-1]
    # avoid ending mid-word if possible
    sp=cut.rfind(' ')
    if sp>n*0.65:cut=cut[:sp]
    return cut.rstrip(' .;:,')+'…'

def parse_relation(pa):
    m=re.match(r'([^()]+?)\s*\(([^()]+?)\s*->\s*([^()]+?)\)',pa or '')
    if not m:return ('unknown','unknown','unknown')
    return tuple(x.strip() for x in m.groups())

def load_all():
    all_entries=[]; shard_meta={}; missing=[]; errors=[]
    shards=json.loads((AUD/'shards.json').read_text())
    for sh in shards:
        n=sh['shard']; fp=AUD/f'shard-{n:02d}.md'
        expected=[p['slug'] for p in sh['posts']]
        if not fp.exists():
            missing.append((n,'file missing')); continue
        entries,txt=shard_entries(fp)
        got=[e['slug'] for e in entries]
        rows=[e['row'] for e in entries]
        cov=re.search(r'(\d+) of (\d+) posts checked; missing: none',txt)
        if got!=expected:
            errors.append((n,'slug order/coverage mismatch',expected,got))
        if not cov or int(cov.group(1))!=len(expected):
            errors.append((n,'missing valid coverage line',cov.group(0) if cov else None))
        for e in entries:
            absent=[f for f in FIELDS if not e.get(f.lower().replace('/','_').replace(' ','_'))]
            if absent: errors.append((n,e['slug'],'missing fields',absent))
        shard_meta[n]={'rows':sh['rows'],'expected':len(expected),'entries':len(entries),'complete':got==expected and bool(cov)}
        all_entries.extend(entries)
    all_entries.sort(key=lambda x:x['row'])
    return all_entries,shard_meta,missing,errors

def generate(final=False):
    entries,meta,missing,errors=load_all()
    prior=json.loads((AUD/'prior-audit-parsed.json').read_text())['entries']
    prior_by_slug={e['slug']:e for e in prior}
    counts=collections.Counter(e['verdict'] for e in entries)
    prio=collections.Counter(e['priority'] for e in entries)
    relcounts=collections.Counter()
    trans=collections.Counter()
    arrow_errors=[]
    for e in entries:
        rel,old,new=parse_relation(e['prior_audit'])
        relcounts[rel]+=1; trans[(old,new)]+=1
        p=prior_by_slug.get(e['slug'])
        if p and old!=p['verdict']: arrow_errors.append((e['row'],e['slug'],p['verdict'],old))
        if new!=e['verdict']: arrow_errors.append((e['row'],e['slug'],e['verdict'],new,'new mismatch'))
    expected_total=sum(m['expected'] for m in meta.values()) if meta else 451
    complete=len(entries)==451 and not errors and not missing
    now='2026-12-12'
    out=[]
    out.append('# EN article audit: independent accuracy and completeness log')
    out.append('')
    out.append('Audit date: 2026-12-11. Consolidation generated 2026-12-12. Scope: all 451 English posts in `src/content/posts/`, in backlog order from `docs/to-do-update-posts.md`. Method: read-only. No article was edited for this audit.')
    out.append('')
    out.append('This file replaces the earlier unverified audit that previously occupied `docs/article-audit.md`. The original input is preserved verbatim at `docs/article-audit/prior-article-audit-input.md` and parsed at `docs/article-audit/prior-audit-parsed.json`.')
    out.append('')
    out.append('## How the re-audit ran')
    out.append('')
    out.append('- 31 shards covering 451 posts, normally 15 posts per shard; shard reports live in `docs/article-audit/shard-XX.md`.')
    out.append('- Audit agents ran read-only under `subagent_general`; because the parent session model is SWE-2.1 Max, that is the model the agents inherited. The earlier audit\'s claim of Muse Ember/Amber 1.1 was not reproducible: that model was not available in `devin models`. Continuation 2026-12-13 in omp (muse-ember-1.1): Devin agent ids were not present in that runtime, so shards 17-31 were resumed/completed by fresh omp task workers preserving partial blocks, max two concurrent; see provenance.md `Continuation 2026-12-13` for the density caveat on shards 17-30.')
    out.append('- The first wave launched five agents; after the owner corrected the concurrency, all subsequent work ran at most two agents at a time, with retries/resumes preferring the original agent context.')
    out.append('- Each auditor was required to read the complete article, check structure against `AGENTS.md`, verify load-bearing versions/prices/limits/commands against live primary sources, cite URLs and the audit date, and compare the result with the prior audit entry.')
    out.append('- A mechanical pre-pass is in `docs/article-audit/mechanical-prepass.md` and `.json`; supplementary scans are in `docs/article-audit/mechanical-supplement.md` and `.json`. Execution details are in `docs/article-audit/provenance.md`.')
    out.append('- Live-source checks are dated 2026-12-11 by the audit contract, even though consolidation continued into 2026-12-12/13.')
    out.append('')
    out.append('## Verdict scale')
    out.append('')
    out.append('- `ok`: accurate and complete enough; no action beyond normal drift.')
    out.append('- `minor`: small fixes such as title case, lengths, dashes, one stale non-critical number, or FAQ count.')
    out.append('- `refresh`: structurally behind or several stale facts, but the topic remains valid.')
    out.append('- `wrong-facts`: a load-bearing claim is false or outdated and can mislead a reader.')
    out.append('- `retire-candidate`: product/service dead or superseded; owner decision needed.')
    out.append('')
    out.append('## Coverage and validation')
    out.append('')
    if complete:
        out.append('Coverage: **451 of 451 posts checked; missing: none.**')
    else:
        out.append(f'Coverage in this draft: **{len(entries)} of 451 posts parsed**. Missing/incomplete shards remain, so this is not final.')
    out.append('')
    out.append('| Check | Result |')
    out.append('|---|---:|')
    out.append(f'| Parsed per-article blocks | {len(entries)} |')
    out.append(f'| Expected posts | 451 |')
    out.append(f'| Shard files with valid coverage lines | {sum(1 for m in meta.values() if m["complete"])} / 31 |')
    out.append(f'| Missing required fields | {sum(1 for e in entries if any(not e.get(f.lower().replace("/","_").replace(" ","_")) for f in FIELDS))} |')
    out.append(f'| Prior-audit arrow mismatches | {len(arrow_errors)} |')
    if errors:
        out.append('')
        out.append('Validation errors remaining:')
        for err in errors[:30]: out.append(f'- `{err}`')
    out.append('')
    out.append('## Summary counts')
    out.append('')
    prior_counts=collections.Counter(e['verdict'] for e in prior)
    out.append('| Verdict | Prior audit | Independent re-audit |')
    out.append('|---|---:|---:|')
    for v in ['ok','minor','refresh','wrong-facts','retire-candidate']:
        out.append(f'| {v} | {prior_counts.get(v,0)} | {counts.get(v,0)} |')
    out.append('')
    out.append('| Priority in re-audit | Posts |')
    out.append('|---|---:|')
    for p in ['high','medium','low']:
        out.append(f'| {p} | {prio.get(p,0)} |')
    out.append('')
    out.append('## Prior-audit reliability')
    out.append('')
    out.append('The prior audit was directionally useful but materially over-optimistic. The independent comparison uses the auditor-supplied classification: `confirmed` means the verdict and main evidence held; `partially confirmed` means the verdict broadly held but some evidence was wrong or incomplete; `corrected` means the verdict or important evidence changed; `contradicted` means the prior conclusion was wrong in the opposite direction.')
    out.append('')
    out.append('| Comparison | Posts |')
    out.append('|---|---:|')
    for k in ['confirmed','partially confirmed','corrected','contradicted','unknown']:
        if relcounts.get(k): out.append(f'| {k} | {relcounts[k]} |')
    out.append('')
    out.append('Most common verdict transitions:')
    out.append('')
    out.append('| Prior -> new | Posts |')
    out.append('|---|---:|')
    for (a,b),n in trans.most_common(12): out.append(f'| {a} -> {b} | {n} |')
    out.append('')
    # Immediate action queue
    wrong=[e for e in entries if e['verdict']=='wrong-facts']
    retire=[e for e in entries if e['verdict']=='retire-candidate']
    refresh=[e for e in entries if e['verdict']=='refresh']
    out.append('## Immediate action queue: wrong facts')
    out.append('')
    out.append('Fix these before refreshing dates or titles on the affected posts. The condensed text below is for triage; the verbatim evidence and source URLs are in the detailed findings later in this file and in the linked shard reports.')
    out.append('')
    for rank,label,subset in [
        (1,'High priority',[e for e in wrong if e['priority']=='high']),
        (2,'Medium priority',[e for e in wrong if e['priority']=='medium']),
        (3,'Low priority',[e for e in wrong if e['priority']=='low'])]:
        out.append(f'### {label} wrong-facts ({len(subset)})')
        out.append('')
        if not subset: out.append('None.')
        for e in sorted(subset,key=lambda x:x['row']):
            out.append(f"- **#{e['row']} `{e['slug']}`** — {shorten(e['wrong_outdated'],520)}")
            out.append(f"  - Needed: {shorten(e['fix_needed'],420)}")
        out.append('')
    if retire:
        out.append('## Retire candidates')
        out.append('')
        for e in retire:
            out.append(f"- **#{e['row']} `{e['slug']}`** — {shorten(e['wrong_outdated'],520)} Needed: {shorten(e['fix_needed'],360)}")
        out.append('')
    out.append('## Refresh queue')
    out.append('')
    out.append('These posts remain valid topics but need structural or multi-fact refreshes. Ordered by priority, then backlog row.')
    out.append('')
    for p in ['high','medium','low']:
        subset=[e for e in refresh if e['priority']==p]
        out.append(f'### {p.capitalize()} priority refresh ({len(subset)})')
        out.append('')
        if not subset: out.append('None.')
        for e in sorted(subset,key=lambda x:x['row']):
            out.append(f"- **#{e['row']} `{e['slug']}`** — {shorten(e['fix_needed'],520)}")
        out.append('')
    out.append('## Cross-cutting remediation themes')
    out.append('')
    out.append('These recur across shards and should be batched after fact-critical fixes:')
    out.append('')
    out.append('- Sentence-case `title`/`meta_title`: the current hard constraint was missed by the prior audit and is the most common reason otherwise accurate posts are `minor`. A conservative stopword-only scan already flags 117 posts, so the true count is higher. Batch-retitle rather than mixing this into every factual rewrite.')
    out.append('- FAQ structure: many posts either lack `## FAQ`, place another H2 after it, or have fewer than 6 questions. Fix while refreshing, but do not treat it as evidence of factual inaccuracy by itself.')
    out.append('- Expired Carrd BF2026 aside: the repeated present-tense promo line appears in 16 posts outside the deal post; see `docs/article-audit/mechanical-supplement.md`.')
    out.append('- Stale Hetzner low-end pricing/CX22 assumptions recur in VPS cost examples. Verify current plan availability and IPv4 pricing before reusing those numbers.')
    out.append('- Absolute `https://www.bitdoze.com/...` internal links appear in 85 post bodies (1,134 occurrences). Convert during editing passes; they are not broken, but they bypass the preferred relative-link form.')
    out.append('- Component prop validation is otherwise clean: across 9,334 widget usages the only unsupported props are three `<Button href=...>` instances in `tinyfish-free-firecrawl-alternative`; `Button.astro` accepts `link` or `url`, so those buttons render as dead `#` links. No missing required props or invalid enum values were found.')
    out.append('- Treat mechanical broken-link flags carefully: `/self-hosted/`, `/services/`, and `/courses/` are real static pages and were false positives in naive slug-only checks. The eight hits on `/astro-vs-nextjs-vs-tanstack-start-which-wins-2026/` were also false positives because canonical frontmatter, not the source filename, determines the published URL.')
    out.append('- Retired taxonomy labels remain as tags in 89 posts (`astro`, `python`, `node`, `vps`, `cloudflare`, `security`, `woocommerce` and similar). This is batch cleanup debt, not a factual error.')
    out.append('- Cover-image debt is broad: 165 posts still use raster JPEG/PNG covers rather than the current SVG-authored WebP system. This should be prioritized separately from factual accuracy; photo covers can remain legitimate for gadget/buying guides.')
    out.append('- SVG inline-visual format debt is broad: 122 posts still use markdown `.svg` references, imported SVG assets, or raw inline `<svg>` blocks rather than the required rendered-WebP diagram pipeline. This is format debt, not automatically missing evidence.')
    out.append('- Component hygiene debt: 30 posts are missing widget imports even though injected MDX widgets keep the build green, and 9 posts contain 16 `<Button>` usages with no `link`/`url`, rendering dead `#` anchors.')
    out.append('- `/go/` affiliate/referral links are healthy in the mechanical scan: 1,321 occurrences, no unknown slugs, and no post missing disclosure wording after manual review of the one heuristic hit.')
    out.append('')
    out.append('## Coverage log by shard')
    out.append('')
    out.append('| Shard | Rows | Posts parsed | Complete | ok | minor | refresh | wrong-facts | retire | Report |')
    out.append('|---:|---|---:|---|---:|---:|---:|---:|---:|---|')
    shardjson=json.loads((AUD/'shards.json').read_text())
    for sh in shardjson:
        n=sh['shard']; m=meta.get(n,{'entries':0,'complete':False})
        sc=collections.Counter(e['verdict'] for e in entries if e['shard']==n)
        out.append(f"| {n:02d} | {sh['rows']} | {m['entries']} / {len(sh['posts'])} | {'yes' if m['complete'] else 'no'} | {sc.get('ok',0)} | {sc.get('minor',0)} | {sc.get('refresh',0)} | {sc.get('wrong-facts',0)} | {sc.get('retire-candidate',0)} | `docs/article-audit/shard-{n:02d}.md` |")
    out.append('')
    out.append('## Detailed findings by shard')
    out.append('')
    out.append('The blocks below are collated from the shard reports. `Checked` records the primary-source evidence; `Wrong/outdated` records false or stale claims; `Missing` records structural/completeness gaps; `Fix needed` is the writer-facing action.')
    out.append('')
    for n in range(1,32):
        subset=[e for e in entries if e['shard']==n]
        if not subset: continue
        out.append(f'## Shard {n:02d} detailed findings')
        out.append('')
        for e in subset:
            block=e['raw_block'].strip()
            out.append(block)
            out.append('')
    if len(entries)<451:
        out.append('## Incomplete shards in this draft')
        out.append('')
        for n in range(1,32):
            m=meta.get(n,{'entries':0,'complete':False,'expected':15})
            if not m['complete']:
                out.append(f'- Shard {n:02d}: {m["entries"]} entries parsed; incomplete or missing coverage line.')
        out.append('')
    return '\n'.join(out), complete, len(entries), errors, missing

if __name__=='__main__':
    final='--final' in sys.argv
    text,complete,n,errors,missing=generate(final)
    target=ROOT/'docs/article-audit.md' if final else Path('/tmp/new-audit-draft.md')
    if final and not complete:
        raise SystemExit(f'refusing to write final: complete={complete}, entries={n}, errors={len(errors)}, missing={missing}')
    target.write_text(text)
    print(target,'written',len(text),'bytes; entries',n,'complete',complete,'errors',len(errors))
