---
cssclasses:
  - reference-theme
ContentType: Reference
URL: ""
Favorite: true
tags:
  - Reference
  - reference
  - documents
  - tax
  - giving
created: 2025-05-17
updated: 2025-12-22
demo: true
What_It_Is: Checklist
Type: Documents & IDs
sylvics-up: "[[00. 💰 Money & Papers Masterpage]]"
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
What has to be on [[Viktor Halasz]]'s table for next spring's return, where each piece is, and which ones I still have to chase. Started two days after this year's meeting on 15 May, the one for 2024, when one missing receipt turned up on my phone and I decided that would be the last time. **No reference numbers in this note.** They are on the papers.

## 🛠️ The reference
| Paper | From | Where it is | Status |
| --- | --- | --- | --- |
| Salary statement for 2025 | Halden payroll | Arrives in January, by post | Waiting |
| Bank year summary | [[🏢 Harbour Mutual Bank]] | A download, in January | Waiting |
| Workshop, sponsorship, essay and panel invoices | Me | Viktor's one folder | **All in**, checked at each first Sunday |
| Course fees, both modules | Vellan Open College | The year's folder | In: [[Receipt - Course fees - Jun 2025]] and the January one |
| Gift to the Brannock staff fund | The hospital's charity office | The year's folder | In: [[Receipt - Brannock ICU staff fund - Jun 2025]] |
| Averley friends' fund, twelve payments | The fund's treasurer | The year's folder, on top | In: [[Receipt - Averley library friends fund - Dec 2025]] |
| Fennick food bank, twelve payments | The community centre | Nowhere yet | **Ask in January** |
| Marsh End shelter, December gift | The shelter | Nowhere yet | **Ask at the vet** |

The year's folder lives on the top shelf of the hall cupboard. Viktor's folder sits inside it, because he asked for *one folder, not a story*, and a folder inside a folder still counts as one.

**In January:** the two downloads, the salary statement, and the two missing receipts. **Before the meeting:** run the filter in the budget sheet and tick this table against it.

## ⚠️ Watch out
- A gift only helps the return if there is a receipt. Two of my four deductible gifts have none yet. That is the food bank and the shelter, the two I think of as the easy ones.
- The side income is about 4,800 euros this year. Whether to register it is [[❓ Register the side income as a business]], and he would rather hear the answer in February than in May.
- Whether the course counts for anything is his call. I keep the receipts either way.
- My notes, not advice. He reads the papers. I carry them.

## 🔗 Related
- [[Viktor Halasz]]: who the folder is for
- [[📌 Collect the papers for the tax return]]: the yearly task this table feeds
- [[🔄 Monthly paperwork]]: where each paper goes into the folder as it arrives
- [[Side income rules summary]]: why the invoices need a folder of their own
- [[0. Giving Portfolio]]: the gifts, and which of them still show *no receipt yet*
