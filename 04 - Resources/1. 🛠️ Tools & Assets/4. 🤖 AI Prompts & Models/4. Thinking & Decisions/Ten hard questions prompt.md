---
cssclasses:
  - tool-theme
ContentType: Tool
Resource_Status: 🗂️ Kept
tags:
  - tool
  - prompt
  - decisions
  - planning
URL:
Pricing: Free
Type: Thinking & Decisions
sylvics-up: "[[00. 🤖 AI Prompts & Models Masterpage]]"
created: 2025-12-14
updated: 2025-12-29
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
- I paste a plan of my own, in ten plain lines, and ask for **ten questions it has not answered**. No advice, no opinion on whether the plan is good. Questions only.
- Written on Sunday 14 December for the paragraph in [[❓ Sabbatical next year or the year after]], with every name taken out: *my partner*, *my employer*, *the fund*. Two weeks before it was decided.
- It is the [[Pre-mortem prompt]] asked kindly. The pre-mortem asks how a plan fails. This asks what I have been avoiding.

```text
Your job here is to QUESTION. Nothing else.
Below is a personal plan in ten lines. Ask me ten questions that the plan
does not answer, hardest first, one line each.
Do not give advice. Do not say whether the plan is good. Do not suggest options.
If a question depends on a fact you do not have, ask for the fact.
```

**How I use it**

1. Write the plan in ten lines first, on paper. If it does not fit, it is not a plan yet.
2. Run the prompt once. Do not ask follow-ups.
3. Mark each question: *answered*, *irrelevant*, or *avoided*.
4. The avoided ones I answer myself, in the decision note, in my own words, or not at all.

> [!note] 14 December
> Ten questions. Six answered already, two irrelevant, two avoided. The avoided pair: *who at work has to agree, and have you asked them?* and *what would you do in the first week?* Both were already open lines in the decision note; the prompt only made me look at them again. One of them is for January.

## ⚖️ Pros & Cons
**Pros**
- Marking a question *avoided* is a small, private confession, and the only kind I seem able to make on a Sunday evening.
- Ten lines in, ten lines out. It cannot drift into advice because there is no room.
- It treats the plan as mine. It has no stake in the flat or the book, which is more than anyone at the kitchen table could say.

**Cons**
- It does not know what matters. *Have you considered a different country?* came third, ahead of anything about [[Jonas Reuter]].
- The decision was made by two people talking on 28 December: [[📜 Take the sabbatical from September 2026]]. The prompt had no part in that, and I would not want it to.
- Six of ten already answered means most of the run was reassurance. Reassurance is the thing I should get elsewhere.

## 🔄 Alternatives
- Asking Jonas what he is afraid of, which I did, and which was better than any ten questions.
- Writing the worst case down and looking at it, which I also did, on the 20th.
