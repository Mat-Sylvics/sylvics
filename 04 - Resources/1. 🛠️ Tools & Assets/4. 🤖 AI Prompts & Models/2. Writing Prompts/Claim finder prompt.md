---
cssclasses:
  - tool-theme
ContentType: Tool
Resource_Status: 🗂️ Kept
tags:
  - tool
  - prompt
  - writing
  - newsletter
  - sources
URL:
Pricing: Free
Type: Writing Prompts
sylvics-up: "[[00. 🤖 AI Prompts & Models Masterpage]]"
created: 2025-07-06
updated: 2025-11-05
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
- I paste a finished issue and ask for a **list of every sentence that claims something is true about the world**: a number, a finding, a *research shows*, a *most people*. It quotes each one. It does not check them. Checking is mine.
- Written on Sunday 6 July, three days after [[📝 Issue 43 - Significant is not the same as true]], in which I had first written a wrong definition of the very thing the issue was about. A reader who is a statistician caught it before it went out. She should not have needed to.
- It is rule 4 of [[House rules for using a model]] turned into a step: *anything it states as fact, I look up*. Here the facts are mine and so is the looking.

```text
Your job here is to COUNT. Nothing else.
Below is a newsletter draft. List every sentence that makes a claim about the world
that a reader could check: numbers, research, history, definitions, generalisations
about people. Quote each sentence exactly. Number them.
Do not judge whether they are true. Do not suggest sources. Do not rewrite anything.
After the list, give the total.
```

**How I use it**

1. Run it after Noor's three comments, before the read-aloud in the [[Newsletter send checklist]].
2. Next to each numbered claim, write the note in this vault it comes from.
3. A claim with no note gets a source opened that evening, or gets cut, or gets *I think*.
4. Definitions are checked against the course notes, never against the model.

## ⚖️ Pros & Cons
**Pros**
- Issues run to between six and fourteen claims. I would have guessed three.
- It catches the generalisations I do not hear as claims: *most teams*, *everyone has sat in that meeting*. Those now get cut or owned.
- In [[📝 Issue 50 - An interval is a kindness]] it listed the sentence about two kinds of interval. I had learned it on the Tuesday and checked it against the lecture again on the Wednesday. It stayed.

**Cons**
- It also lists my own experience as a claim. *I have said that sentence myself* is not something to source.
- It cannot see a claim hidden in a word. *Merely* does a lot of quiet asserting.
- The list makes an issue look like a legal document, and for half an hour I write like one. The read-aloud fixes that.

## 🔄 Alternatives
- The *Built from* list on each issue, which is supposed to do this and only does it for the claims I meant to make.
- Noor, who asks *how do you know?* about one sentence per issue, and it is always the right one.
