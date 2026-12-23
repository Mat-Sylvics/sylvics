---
cssclasses:
  - tool-theme
ContentType: Tool
Resource_Status: 🗂️ Kept
tags:
  - tool
  - statistics
  - study
  - spaced-repetition
URL:
App: "[[Flashcard app]]"
Pricing: Free
Type: Study Tools
File: "[[Statistics flashcard deck.csv]]"
sylvics-up: "[[00. ⚙️ Software & Apps Masterpage]]"
created: 2025-02-02
updated: 2025-06-10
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
    icon: ⚙️
    label: Made in
    key: App
    type: folder_select
    folder: 04 - Resources/1. 🛠️ Tools & Assets/1. ⚙️ Software & Apps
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
Kind: File
---

```sylvics-view
EntityDashboardHero
```

## ▶️ How to use
Import the file into the [[Flashcard app]]: one card per row, front, back, and the lecture it came from. Ten minutes a day; the app decides what you see.

## 📍 Where it came from
Built through the spring module of [[00. Statistics for Product Decisions I Hub]], from 2 February to the final on 10 June: five to ten cards a week, written on the tram home after each lecture. It carried most of [[🧪 Spaced review of lecture notes]] in the six weeks before the final. Midterm 68, final 74. Not all of that is the deck, and not none.

## ⚠️ Watch out
- The best cards ask *what is wrong with this sentence*. The wrong definition of a confidence interval is on four of them, and I can now hear it across a room.
- Formula cards are the weakest. I could recite the standard error and not say when to use it.
- Anyone else's deck. I downloaded one, understood the answers and none of the questions. Write your own.
