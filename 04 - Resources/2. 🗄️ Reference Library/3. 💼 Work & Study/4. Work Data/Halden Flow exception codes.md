---
cssclasses:
  - reference-theme
ContentType: Reference
URL: ""
Favorite: true
tags:
  - Reference
  - reference
  - halden
  - exceptions
  - codes
created: 2025-01-08
updated: 2025-03-20
demo: true
What_It_Is: Data guide
Type: Work Data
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
The **23 exception types** Halden Flow recognises, and what makes each one fire. Fictional product, real headache. I wrote the table on 8 January because I had been saying *exception* for a year as if it were one thing ([[🔤 Exception, in freight]]), and [[Exception list queries]] would not run on a loose word.

## 🛠️ The reference
Grouped the way a dispatcher thinks about them, not the way the database stores them.

| # | Code | Group | Fires when |
| ---: | --- | --- | --- |
| 1 | `LATE-PU` | Late | Pickup not confirmed 60 minutes after the booked slot |
| 2 | `LATE-DL` | Late | Delivery not confirmed 60 minutes after the booked slot |
| 3 | `ETA-SLIP` | Late | The carrier's estimate moves by more than two hours |
| 4 | `MISS-CUT` | Late | The shipment misses the terminal or depot cut-off |
| 5 | `NO-SHOW` | Late | The carrier does not turn up at all and says nothing |
| 6 | `HOLD-CUS` | Held | Customs holds the shipment |
| 7 | `HOLD-DOC` | Held | A required document is missing or rejected |
| 8 | `HOLD-PAY` | Held | Released only against a payment nobody has made |
| 9 | `HOLD-TERM` | Held | The terminal holds it for its own reasons |
| 10 | `DMG` | Goods | Damage reported at any scan |
| 11 | `SHORT` | Goods | Fewer pieces arrive than were booked |
| 12 | `OVER` | Goods | More pieces arrive than were booked |
| 13 | `TEMP` | Goods | A temperature reading leaves the agreed range |
| 14 | `REFUSED` | Goods | The consignee refuses the delivery |
| 15 | `MISROUTE` | Routing | A scan appears at a place that is not on the route |
| 16 | `ADDR` | Routing | The address cannot be found or is wrong |
| 17 | `SPLIT` | Routing | One shipment is travelling as two or more |
| 18 | `ROLLED` | Routing | Moved to a later sailing or departure |
| 19 | `RETURN` | Routing | On its way back to the sender |
| 20 | `NO-SCAN` | Data | No event at all for twelve hours while in transit |
| 21 | `DUP` | Data | The same booking exists twice |
| 22 | `MISMATCH` | Data | Weight or dimensions differ from the booking by more than 10 percent |
| 23 | `POD-MISS` | Data | Delivered, but no proof of delivery after 24 hours |

The five *Late* codes are most of every list I have ever counted. `NO-SCAN` is the one dispatchers fear, because silence is the only exception that does not announce itself.

## ⚠️ Watch out
- **A code is not a cause.** `LATE-DL` says the lorry was late. It does not say whether the lorry, the gate or the booking was at fault.
- One shipment can carry several codes at once. Count shipments or count exceptions, and say which. I got this wrong in the first draft of the pilot numbers.
- The thresholds (60 minutes, two hours, twelve hours) are defaults. Kestrel has changed two of them, so their list is not comparable with anyone else's without checking.
- After 20 March auto-triage groups by these codes. If a code is ever added, the rules in [[📂 Exceptions Inbox general availability]] need a line for it the same day.

## 🔗 Related
- [[🔤 Exception, in freight]]: the word, defined before the codes
- [[Exception list queries]]: the saved queries that group by these codes
- [[Exception event stream fields]]: where each code travels once it has fired
- [[📂 Exceptions Inbox general availability]]: the auto-triage rules built on this table
