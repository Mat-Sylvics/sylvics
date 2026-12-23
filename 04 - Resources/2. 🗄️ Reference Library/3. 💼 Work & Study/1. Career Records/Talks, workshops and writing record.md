---
cssclasses:
  - reference-theme
ContentType: Reference
URL: ""
Favorite: false
tags:
  - Reference
  - reference
  - career
  - speaking
  - writing
created: 2025-01-11
updated: 2025-12-03
demo: true
What_It_Is: Record
Type: Career Records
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
Everything I have stood up in front of, or written for somebody else's page, with the date, who asked, and **one line on how it went**. Started on Saturday 11 January with a single row, the 2024 workshop, when I filed its invoice. The newsletter is not in the table: it is its own record, in [[📂 Slack in the System - 2025 issues]].

## 🛠️ The reference
| Date | What | For | Paid | How it went |
| --- | --- | --- | ---: | --- |
| Oct 2024 | Half-day roadmap workshop | [[🏢 Brightwater Studio]] | 1,200 | Leona asked whether I had meant to charge so little |
| 11 Apr 2025 | Half-day pricing workshop | Brightwater Studio | 1,400 | Five evenings of preparation, and the preparation was the work |
| 30 Sep 2025 | Guest essay on rebuilding note systems | [[🏢 The Product Ledger]] | 350 | Desmond cut 300 words from the first third and was right four paragraphs running |
| 8 Oct 2025 | Panel on exception handling, Hamburg | [[🏢 Freight Tech Forum]] | 250 | One thing said badly, two said well |
| 21 Nov 2025 | Half-day metrics workshop | Brightwater Studio | 1,600 | Run with chalk on my trousers after the deadlift |
| Dec 2025 | Guest session on experiments in product work, 45 minutes | [[🏢 Vellan Open College]] | 120 | The front of the room felt different from the third row |

**What the table says when I read down it**

1. Four of the six came from people I already knew: Leona three times, Hale once. The other two were strangers who wrote first, Desmond after issue 42 and Clara Engel in July. I have never answered an open call.
2. The best-received ones were the ones where I talked about something that went wrong. The panel went well once I stopped trying to sound like a panel.
3. Six in fourteen months is about the right amount alongside a job and a course. Eight would not be.

## ⚠️ Watch out
- Every paid row is declared side work under the contract, and every one of them is in Viktor's folder. The money is in the invoices, not here.
- No Halden customer or colleague is named in anything I give outside work. The essay and the panel were both checked for this the night before.
- *How it went* is my reading on the day. Ask the person who booked me before quoting any of it as feedback.

## 🔗 Related
- [[Workshop terms and day rate]]: the page that sets the price of three of the rows
- [[Curriculum vitae, current]]: where this table becomes one line
- [[🎫 Freight Tech Forum panel]]: the panel, written up properly
- [[⭐ Teach an evening class]]: what the last row started
- [[Side income rules summary]]: what the paid column means at tax time
