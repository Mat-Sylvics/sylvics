---
cssclasses:
  - tool-theme
ContentType: Tool
Kind: App
Resource_Status: 🗂️ Kept
tags:
  - tool
  - app
  - paperwork
  - scanning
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

## ⚡ At a glance
| | |
| --- | --- |
| **What** | The scanning setting in the phone's camera: paper in, a named PDF out |
| **Name** | `date on the paper` `who` `what`, before it leaves the phone: `2025-11-24 Brightwater invoice MC-2025-007` |
| **Folder** | One per year, one per month inside it. No folders by type |
| **Freelance papers** | A second copy in [[Viktor Halasz]]'s one folder |
| **Worth a note too** | Anything with a warranty or over about 200 euros, like [[Receipt - Laptop - Oct 2025]] |
| **Keep the paper** | Contracts, the lease, anything from the revenue office, payslips |
| **Shred** | Envelopes, marketing, the second copy of anything |
| **Never scan** | The passport, the identity card, the birth certificate |

## 🧰 How do I…
**…scan a page?** The scanning setting in the phone's camera. Page flat on the desk, under the lamp so my head's shadow is not on the amount, one page per image. It crops the edges itself.

**…catch up a missed month?** The paper goes in the front of the year's folder, unsorted, and waits for the first Sunday ([[🔄 Monthly paperwork]]). Not the hall table.

The reasons behind each rule are in [[Scanning and filing paperwork]].

## ⚠️ Watch out
- Left alone it names everything with a number. In May one receipt was missing from Viktor's pile and turned up on my phone, still called a number.
- A scan is not the original. The grey folder in the hall cupboard is.
