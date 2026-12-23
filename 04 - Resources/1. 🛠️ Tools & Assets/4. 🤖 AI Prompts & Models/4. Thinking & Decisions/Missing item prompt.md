---
cssclasses:
  - tool-theme
ContentType: Tool
Resource_Status: 🗂️ Kept
tags:
  - tool
  - prompt
  - travel
  - packing
URL:
Pricing: Free
Type: Thinking & Decisions
sylvics-up: "[[00. 🤖 AI Prompts & Models Masterpage]]"
created: 2025-09-22
updated: 2025-12-23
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
What_It_Is: Prompt
---

```sylvics-view
EntityDashboardHero
```


## 💡 Use Case
- Before a trip I paste the packing list and the plan, day by day, and ask **one question per day about something the list does not cover**. It may not add items. I add them, or I decide not to.
- Written on Monday 22 September, the night after [[✈️ Sarn Ridge climbing weekend]], while annotating [[Climbing weekend kit list]] and finding three things missing: skin balm, a second pair of socks, hut slippers.
- Tested that same evening on the list as it stood on the Friday, with the plan as I knew it then. It asked about my hands after a day on sandstone, and about wet grass on the second morning. It did not ask about slippers. Nobody could have.

```text
Your job here is to QUESTION. Nothing else.
Below are a packing list and a day-by-day plan: where I sleep, what I do,
the weather forecast. For each day, ask me one question about something
I may need that the list does not cover.
Do not add items to the list. Do not recommend products.
```

**How I use it**

1. Write the list myself, on the floor, with everything laid out.
2. Write the plan: one line per day, with where I sleep and the forecast.
3. Run the prompt. Answer each question with *packed*, *added* or *will manage*.
4. *Will manage* is allowed. Most trips need fewer things than a list wants.

## ⚖️ Pros & Cons
**Pros**
- A question per day makes me picture each day, which is what I fail to do when I pack the night before.
- *Do not add items* keeps the list mine. The one time I let it suggest, it suggested eleven things and a second bag.
- Used on 23 December for [[✈️ Christmas in Averley]]. Its question about the second day was whether Mum's front room was warm enough to sit and read in. It is not. A second jumper went in.

**Cons**
- It asks about the obvious things first, at length. Day one is usually *do you have your ticket?*
- It knows nothing about the people. Caleb would have told me about slippers in one sentence.
- For a weekend at home it is ridiculous, and I have caught myself reaching for it anyway.

## 🔄 Alternatives
- Asking the person who has done the trip before. Dario, for anything at [[🏞️ Sarn Ridge]].
- The annotated list from last time, which is the better tool. This prompt is for trips that do not have one yet.
