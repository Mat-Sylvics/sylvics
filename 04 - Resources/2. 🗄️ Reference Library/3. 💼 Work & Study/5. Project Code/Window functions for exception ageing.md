---
cssclasses:
  - reference-theme
ContentType: Reference
URL: ""
tags:
  - Reference
  - reference
  - sql
  - exceptions
  - ageing
  - project-code
created: 2025-02-06
updated: 2025-03-20
demo: true
What_It_Is: Code
Type: Project Code
sylvics-up: "[[00. 💼 Work & Study Masterpage]]"
sylvics-fullscreen: true
Immersive_Header: Compact
Header_Schema:
  - color: "#e5e7eb"
    icon: 🧩
    label: What it is
    key: Kind_Label
    type: formula
    formula: "if(p.What_It_Is) return String(p.What_It_Is); const me=p.file&&p.file.path; const base=me?me.split('/').pop().replace(/\\.md$/,''):''; const bare=(v)=>String(Array.isArray(v)?v[0]:(v||'')).replace(/^.*?\\[\\[|\\]\\].*$/g,'').split('|')[0].trim(); if(/^app$/i.test(String(p.Kind||''))){ let k=0; for(const x of app.vault.getMarkdownFiles()){ if(x.path===me) continue; const c0=app.metadataCache.getFileCache(x); const a=c0&&c0.frontmatter&&c0.frontmatter.App; if(a&&bare(a)===base) k++; } return k?'App · '+k+(k===1?' file':' files')+' made in it':'App or service'; } const n=bare(p.File); if(!n) return 'A note'; const e=(n.split('.').pop()||'').toLowerCase(); const M={svg:'SVG drawing',png:'PNG image',jpg:'JPG photo',jpeg:'JPG photo',gif:'GIF image',webp:'WebP image',html:'HTML page',css:'CSS file',js:'JavaScript',ts:'TypeScript',py:'Python script',sql:'SQL query',sh:'Shell script',csv:'CSV table',xlsx:'Spreadsheet',json:'JSON data',md:'Markdown',txt:'Text file',pdf:'PDF',pptx:'Slide deck',docx:'Word document',yaml:'YAML',yml:'YAML',ipynb:'Notebook',r:'R script'}; return M[e]||(e.toUpperCase()+' file');"
    hideZero: false
  - color: "#e5e7eb"
    icon: 🗓️
    label: Last checked
    key: updated
    type: date
    subFormula: "const v=p.updated; if(!v||/^(Receipt|Keepsake)$/i.test(String(p.What_It_Is||''))) return ''; const d=new Date(typeof v==='string'?v.slice(0,10)+'T12:00:00':v); if(isNaN(d.getTime())) return ''; const now=clock&&clock.now?clock.now():new Date(); const m=Math.floor((now.getTime()-d.getTime())/(30.44*864e5)); const t=m<1?'This month':m===1?'A month ago':m<12?m+' months ago':(m<24?'Over a year ago':Math.floor(m/12)+' years ago'); const goes=!p.What_It_Is||/^(Rules|Summary|Agreement|Settings|Dates|List|Checklist|Data guide|Record|Reference)$/i.test(String(p.What_It_Is)); return m>=6&&goes?'<span style=\"color:#f59e0b\">'+t+' · worth a re-check</span>':t;"
    hideZero: false
  - color: "#e5e7eb"
    icon: 🧭
    label: Life area
    key: Life_Area_Card
    type: formula
    formula: "const me=(p.file&&p.file.path)||''; const segs=me.split('/'); const i=segs.findIndex((x)=>/Reference Library$/.test(x)); if(i<0) return ''; const fo=app.vault.getAbstractFileByPath(segs.slice(0,i+2).join('/')); const mp=fo&&fo.children&&fo.children.find((c)=>c.extension==='md'&&/^00\\./.test(c.basename)); const c0=mp&&app.metadataCache.getFileCache(mp); const fm=c0&&c0.frontmatter; const l=String((fm&&fm.Life_Area)||'').replace(/^.*?\\[\\[|\\]\\].*$/g,'').split('|')[0]; const f=l?app.metadataCache.getFirstLinkpathDest(l,mp.path):null; if(!f) return ''; const n=String((f.parent&&f.parent.name)||f.basename).replace(/^\\d+\\.\\s*/,''); return { html: n+' ↗', link: f.path };"
    hideZero: false
    hideEmpty: true
  - color: "#e5e7eb"
    icon: 🔗
    label: Used in
    key: Used_In
    type: formula
    formula: "const me=p.file&&p.file.path; const base=me?me.split('/').pop().replace(/\\.md$/,''):''; const bare=(v)=>String(Array.isArray(v)?v[0]:(v||'')).replace(/^.*?\\[\\[|\\]\\].*$/g,'').split('|')[0].trim(); const n=bare(p.File); const f=n?app.metadataCache.getFirstLinkpathDest(n,me||''):null; const rl=app.metadataCache.resolvedLinks||{}; const fmOf=(s)=>{ const f0=app.vault.getAbstractFileByPath(s); const c0=f0&&app.metadataCache.getFileCache(f0); return c0&&c0.frontmatter; }; const madeHere=(fm)=>!!(fm&&fm.App&&bare(fm.App)===base); const skip=(s)=>s===me||/^(07 - Journal|99 - Meta)\\//.test(s)||/(^|\\/)_(claude_backups|to_delete|art-backup)/.test(s)||/(^|\\/)00\\.[^\\/]*$/.test(s); const keys=[base,f?f.name:''].filter(Boolean); const seen=new Set(); for(const s in rl){ if(skip(s)) continue; const o=rl[s]; if(((me&&o[me])||(f&&o[f.path]))&&!madeHere(fmOf(s))) seen.add(s); } for(const x of app.vault.getMarkdownFiles()){ if(seen.has(x.path)||skip(x.path)) continue; const c0=app.metadataCache.getFileCache(x); const fm=c0&&c0.frontmatter; if(!fm||madeHere(fm)) continue; const t=JSON.stringify(fm); if(keys.some((k)=>t.includes('[['+k+']]')||t.includes('[['+k+'|')||t.includes('[['+k+'#'))) seen.add(x.path); } const c=seen.size; return c===0?'':c+(c===1?' note':' notes');"
    emptyText: Not linked yet
    hideZero: false
---

```sylvics-view
EntityDashboardHero
```

## 📌 In short
**Three patterns: rank within a group, compare with the previous row, running count.** [[Priya Raman]] taught me these on the Thursday after Rotterdam, in forty minutes at her desk. I rewrote the comments in my own words so that I would have to understand them. They are why the pilot report could say that the list is not only long but old at the bottom, and they checked the rewritten rules for [[📂 Exceptions Inbox general availability]] in March.

## 🛠️ The reference
Three patterns, all answering one question from the dispatch floor: **how old is this exception, compared with the others this dispatcher is looking at**.
1. **Rank within a group.** Row 1 is the one they have been ignoring longest.
2. **Compare with the previous row.** The gap between *it went wrong* and *somebody looked*.
3. **Running count.** The list filling up before 09:00.

```sql
-- How old is this exception, compared with the others this dispatcher is looking at?
-- Three patterns from Priya, comments rewritten in my words so that I had to understand them.
-- Slow on the full table: run on one customer and one week at a time.

-- 1. Rank within a group.
-- one line per open exception, numbered oldest first, per dispatcher
-- rn = 1 is the oldest thing on that person's list
select
    dispatcher_id,
    exception_id,
    opened_at,
    row_number() over (partition by dispatcher_id order by opened_at) as rn
from open_exceptions;

-- 2. Compare with the previous row.
-- for one shipment, each event next to the one before it:
-- the gap between "it went wrong" and "somebody looked"
select
    shipment_id,
    event_id,
    status,
    received_at,
    received_at - lag(received_at) over (partition by shipment_id order by received_at) as gap
from exception_events;

-- 3. Running count.
-- for each hour of the morning, how many have arrived so far: the list filling up before 09:00
select
    date_trunc('hour', received_at) as hour,
    count(*) as arrived,
    sum(count(*)) over (order by date_trunc('hour', received_at)) as arrived_so_far
from exception_events
where received_at::time < time '09:00'
group by date_trunc('hour', received_at)
order by hour;

-- Forget the "order by" inside over() and the answer is confident nonsense.
```

## ⚠️ Watch out
- Forget the ordering inside `over()` and the answer is confident nonsense.
- Slow on the full table. One customer and one week at a time.
- This is the upper edge of [[♦️ SQL for product questions]] for me. Past here I ask.

## 🔗 Related
- [[Priya Raman]]
- [[📂 Exceptions Inbox general availability]]
- [[♦️ SQL for product questions]]
