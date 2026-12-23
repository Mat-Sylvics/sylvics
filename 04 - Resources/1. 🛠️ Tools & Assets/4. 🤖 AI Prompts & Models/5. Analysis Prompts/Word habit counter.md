---
cssclasses:
  - tool-theme
ContentType: Tool
Resource_Status: 🗂️ Kept
tags:
  - tool
  - prompt
  - writing
  - counting
URL:
Pricing: Free
Type: Analysis Prompts
sylvics-up: "[[00. 🤖 AI Prompts & Models Masterpage]]"
created: 2025-03-02
updated: 2025-11-23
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
- Counts **how often I use a fixed list of words** across a batch of my own published issues, and returns each count with the issue and the sentence it sits in.
- The list is mine and short. It comes from what [[Plain-words rewrite prompt]] keeps pointing at: *alignment*, *surface* as a verb, *going forward*, *leverage*, *learnings*. The model does not add words to it.
- Counting is one of the three verbs in [[House rules for using a model]]. This is the purest case: it reads, it counts, it says nothing about whether the sentence is any good.
- First run on Sunday 2 March over issues 31 to 35. Run again on 23 November over the whole year, the week after rereading [[📖 Orwell on stale language]], when I had reason to look.

```text
Below are newsletter issues, separated by lines of five dashes.
Count every use of these words and phrases, and only these:
alignment / surface (as a verb) / going forward / leverage (as a verb) / learnings
For each one give: the total, then each issue number and the full sentence.
Do not comment on the sentences. Do not suggest replacements.
If you are unsure whether a use counts, list it separately as UNSURE.
```

**How I use it**

1. Paste only published issues. Nothing from work, which has its own rules.
2. Run the prompt as written. No follow-up questions to it.
3. Check five sentences against the issues myself.
4. Write the totals in that week's note. Fix nothing in old issues of [[📂 Slack in the System - 2025 issues]].

## ⚖️ Pros & Cons
**Pros**
- *Alignment* appeared six times in issues 31 to 42 and once in all the issues since. I would not have believed either number without the sentences next to them.
- The UNSURE list is the useful part. It is where *surface* is a noun and I have to look.
- It is a mirror with no opinion, which is the only kind I can stand to look in on a Sunday.

**Cons**
- It counts what I already suspect. A word I do not know I overuse never makes the list.
- In March it missed two uses that were split across a line break in the paste. Counts are quoted as *at least*.
- Counting the words made me avoid them, and I have found substitutes that are just as empty. *Clarity* is up.

## 🔄 Alternatives
- The search box in the platform's archive, one word at a time. Exact and tedious.
- Noor, who notices the words without counting them and says so in one of her three comments.
