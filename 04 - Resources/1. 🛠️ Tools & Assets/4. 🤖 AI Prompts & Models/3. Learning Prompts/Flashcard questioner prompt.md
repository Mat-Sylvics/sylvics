---
cssclasses:
  - tool-theme
ContentType: Tool
Resource_Status: 🗂️ Kept
tags:
  - tool
  - prompt
  - statistics
  - study
  - flashcards
URL:
Pricing: Free
Type: Learning Prompts
sylvics-up: "[[00. 🤖 AI Prompts & Models Masterpage]]"
created: 2025-03-09
updated: 2025-06-08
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
- Once a week I paste the cards I wrote that week for the [[Statistics flashcard deck]] and ask, for each card, **one question I could only answer if I understood it**. The card stays as I wrote it. The model may question. It may not improve the card.
- Written on Sunday 9 March, after I noticed I could recite the standard error and not say when to use it. A card that can be passed by recitation is a card that teaches recitation.
- Ran every Sunday of the spring module of [[📂 Statistics for Product Decisions]], last on 8 June, two days before the final.

```text
Your job here is to QUESTION. Nothing else.
Below are flashcards I wrote, one per line, question then answer.
For each card, ask me one question that someone who had only memorised
the answer could not answer. Use a new situation, not a reworded card.
Do not tell me the answers. Do not rewrite or correct the cards.
```

**How I use it**

1. Paste the week's cards, five to ten, exactly as written.
2. Answer each question aloud, then in one written sentence.
3. A question I cannot answer means the card is a recitation card. I rewrite the card myself, usually as *when would you use this?*
4. Questions that stump me twice go to Tuesday, for [[Hale Winter]] or for Rasmus before class.

## ⚖️ Pros & Cons
**Pros**
- It found the formula cards in one pass. Eleven of the first forty failed. All eleven were formulas.
- *A new situation* is the instruction that matters. It moves a definition from the lecture's example to a delivery or a queue, where I actually need it.
- Rewriting the failed card is the best ten minutes of the week. The new card is in my words, as the deck requires.

**Cons**
- Some of its questions are subtly wrong. Twice I argued with a question for ten minutes before checking the lecture notes and finding I was right.
- It is generous. A vague answer gets *good*, so I mark my own answers and ignore its opinion.
- It does nothing for the cards I wrote badly in the first place. [[🔤 p-value]] took three rewrites and a person.

## 🔄 Alternatives
- Explaining the card to Rasmus Kjær before class. Better, and he only does Tuesdays.
- The [[Statistics tutor prompt]], for a problem I have got wrong. This one is for cards I think I have got right.
