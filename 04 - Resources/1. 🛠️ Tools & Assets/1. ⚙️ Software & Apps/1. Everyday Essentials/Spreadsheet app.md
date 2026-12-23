---
cssclasses:
  - tool-theme
ContentType: Tool
Kind: App
Resource_Status: 🗂️ Kept
tags:
  - tool
  - app
  - spreadsheet
URL:
File:
Pricing: Free
Type: Everyday Essentials
sylvics-up: "[[00. ⚙️ Software & Apps Masterpage]]"
created: 2025-01-05
updated: 2025-12-31
demo: true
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
    icon: 💳
    label: Price
    key: Pricing
    type: text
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
  - color: "#e5e7eb"
    icon: 🏷️
    label: Status
    key: Resource_Status
    type: select
    options:
      - 🆕 New
      - 🔧 In use
      - 🗂️ Kept
    hideZero: false
Dashboard_Layout:
  - icon: 🛠️
    label: File
    key: ""
    type: tool_card
    width: 100%
    hideEmpty: true
---

```sylvics-view
EntityDashboardHero
```

## ⚡ Formulas I reuse
Paste, then point the names at the right cells.

| For | Formula |
| --- | --- |
| Middle value, not the average | `=MEDIAN(range)` |
| The 90th percentile | `=PERCENTILE.INC(range, 0.9)` |
| Count one kind of row | `=COUNTIF(range, "late")` |
| Margin of a 95% interval for a proportion | `=1.96*SQRT(p*(1-p)/n)` |
| The interval itself | `=p-margin` and `=p+margin` |
| Sample per group, two proportions | `=ROUNDUP((NORMSINV(1-alpha/2)*SQRT(2*(p+d/2)*(1-(p+d/2)))+NORMSINV(power)*SQRT(p*(1-p)+(p+d)*(1-p-d)))^2/d^2, 0)` |

The last one is the [[A-B test sample size sheet]] in one cell. With p 0.40, d 0.05, alpha 0.05, power 0.80 it gives 1,534.

## ⚙️ My setup
The ordinary spreadsheet program on the laptop. Free. One file per question; the note beside a sheet says what it is for, the sheet does the sums.

## ⚠️ Watch out
- Assumptions hide across tabs. One copy of each, in one place, or a script: [[Sample size calculator script]].
- Free text never counts cleanly. *late*, *Late* and *L8* are three rows to `COUNTIF` and one thing.
