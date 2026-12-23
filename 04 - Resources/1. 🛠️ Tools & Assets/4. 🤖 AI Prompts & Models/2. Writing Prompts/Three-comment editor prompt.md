---
cssclasses:
  - tool-theme
ContentType: Tool
Resource_Status: 🗂️ Kept
tags:
  - tool
  - prompt
  - writing
URL:
Pricing: Free
Type: Writing Prompts
sylvics-up: "[[00. 🤖 AI Prompts & Models Masterpage]]"
created: 2025-06-18
updated: 2025-10-19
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
- A stand-in for [[Noor Haddad]] when she is away or the draft is too rough to send her: the model reads an issue draft and returns **exactly three comments**, in her format from [[🧭 Noor's three comments]].
- Only for drafts that already exist. The 300 words of [[🔹 Write 300 words]] are never written by anything but me.
- First used on 18 June, the week issue 42 went out, when Noor was at a book fair.

```text
Your job here is to COMMENT. Nothing else.
Below is a finished draft. Give me exactly three comments and nothing more:
1. One cut: the sentence or paragraph that would most improve the draft if removed.
2. One question: the place where a reader would ask "what do you mean?".
3. One line you liked, quoted.
Do not rewrite anything. Do not add a fourth comment.

DRAFT:
[paste here]
```

**How I use it**

1. Paste the finished draft, names already removed.
2. Ask for *one cut, one question, one line you liked, and nothing else*.
3. Take the cut seriously, answer the question in the draft, ignore the compliment.
4. If the issue matters, send it to Noor anyway.

> [!note] Record, October
> Used on six drafts. Noor's comments changed five issues; this changed two. It stays in the library as a spare tyre.

## ⚖️ Pros & Cons
**Pros**
- Three comments is a limit a model respects better than *any thoughts?*
- The cut is usually right. It finds the paragraph where I was clearing my throat.

**Cons**
- The line it *liked* is always the most quotable one, never the truest one.
- Its question is polite. Noor's question is the one I was avoiding.
- It has never once told me the piece is not ready.

## 🔄 Alternatives
- Noor. Slower, better, and she notices when I am hiding.
- Reading the draft aloud to Pallet, who leaves at the weak paragraph.
