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
  - project-code
created: 2025-01-08
updated: 2025-02-07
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
Written for [[📌 Measure how long Kestrel's exception list really is]]. They produced the number that framed [[📂 Exceptions Inbox general availability]]: a median of 214. I stopped asking for every number, which is most of what [[♦️ SQL for product questions]] means in practice.

## 🛠️ The reference
Six saved queries, each with a comment at the top saying what question it answers. Run them on one customer and one week while writing, then on the lot. They read from `open_exceptions`, the list as it stands at 09:00, when a dispatcher sits down.

```sql
-- How long is a dispatcher's exception list, really? Six questions for the Kestrel pilot.
-- open_exceptions: one row per exception still open at 09:00 local on snapshot_date,
-- the moment a dispatcher sits down. Built from the exception stream.
-- Style: "SQL style notes for saved queries". One customer, one week while writing.

-- 1. Open exceptions per dispatcher at 09:00, as a median and not an average.
--    Last run 7 Feb 2025: median 214.
with per_dispatcher as (
    select
        snapshot_date,
        dispatcher_id,
        count(*) as open_exceptions
    from open_exceptions
    group by snapshot_date, dispatcher_id
)
select percentile_cont(0.5) within group (order by open_exceptions) as median_open
from per_dispatcher;

-- 2. The same, split by exception type.
select
    type_code,
    count(*) as open_exceptions
from open_exceptions
group by type_code
order by open_exceptions desc;

-- 3. Age of the oldest open exception on each list, in hours, at 09:00.
select
    snapshot_date,
    dispatcher_id,
    max(extract(epoch from (snapshot_date + time '09:00' - opened_at)) / 3600) as oldest_open_hours
from open_exceptions
group by snapshot_date, dispatcher_id;

-- 4. How many close without anybody touching them.
select
    count(*) filter (where status = 'closed untouched') as closed_untouched,
    count(*) as all_closed
from exception_events
where status in ('resolved', 'closed untouched');

-- 5. Open at 09:00, by weekday.
select
    extract(isodow from snapshot_date) as weekday,
    count(*) as open_exceptions
from open_exceptions
group by weekday
order by weekday;

-- 6. Show me Tuesday: one real list, not an average.
select
    dispatcher_id,
    exception_id,
    type_code,
    opened_at
from open_exceptions
where extract(isodow from snapshot_date) = 2
order by dispatcher_id, opened_at;
```

## ⚠️ Watch out
- The first versions were written the way I think, in one long line. They were rewritten in February to follow [[SQL style notes for saved queries]].
- The analytics dashboard shows the average and hides the dispatcher with 600. Query 1 is a median for that reason.

## 🔗 Related
- [[📌 Measure how long Kestrel's exception list really is]]
- [[📂 Exceptions Inbox general availability]]
- [[♦️ SQL for product questions]]
- [[SQL style notes for saved queries]]
