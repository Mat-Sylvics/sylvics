---
cssclasses:
  - tool-theme
ContentType: Tool
Resource_Status: 🗂️ Kept
tags:
  - tool
  - prompt
  - rules
  - template
URL:
Pricing: Free
Type: Prompt Craft
sylvics-up: "[[00. 🤖 AI Prompts & Models Masterpage]]"
created: 2025-01-19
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
- Four lines that go into **every** prompt I give a model, written on Sunday 19 January, a week after [[House rules for using a model]]. The house rules say what a model may do. These lines tell the model, so I do not have to remember to.
- Before the lines go in, the paste gets cleaned. That half is for me and takes longer.
- Every prompt here carries them, with only the verb changed: [[Three-comment editor prompt]], [[Interview synthesis prompt]] and the rest. The [[Statistics tutor prompt]] keeps its own line at the very top and these underneath.

```text
Your job here is to [EDIT / QUESTION / COUNT]. Nothing else.
Do not write new sentences for me to use. Do not offer a draft, an example paragraph or a rewrite.
If you state a fact, say where it comes from, or say that you are not sure.
If something I ask needs a different verb, stop and tell me instead of doing it.
```

**How I clean the paste**

1. Company names become *the company*. Customers become *Customer A*, *Customer B*, the same letter all the way through.
2. Colleagues become roles: *the engineer*, *my manager*. Friends become *a friend*.
3. Numbers from work are blurred or taken out. Numbers about my own life can stay.
4. Search the paste for capital letters in the middle of sentences. That is where names hide.
5. Then paste, with the four lines on top.

## ⚖️ Pros & Cons
**Pros**
- The last line is the one that earns its place. It has stopped three prompts in their tracks, each time correctly, because what I had asked for was a draft wearing a disguise.
- Writing the verb in capitals makes me choose it. Twice I could not, and those prompts were never sent.
- The capital-letter search in step 4 has caught a customer's name in a quotation that I had read four times.

**Cons**
- The model obeys the lines most of the time. *Most* is why I still read every answer as if it might be a draft.
- Cleaning takes longer than asking. For a short question it makes the whole thing not worth it, which may be the point.
- Line three gets an *I am not sure* on nearly everything, which is honest and not very useful.

## 🔄 Alternatives
- Trusting myself to remember the house rules at 22:00. See [[Rules for this vault]] for how that usually goes.
- Not asking. The default, and the right answer more often than this folder suggests.
