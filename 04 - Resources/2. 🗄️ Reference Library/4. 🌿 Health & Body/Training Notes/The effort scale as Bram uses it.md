---
cssclasses:
  - reference-theme
ContentType: Reference
URL: ""
Favorite: false
tags:
  - Reference
  - reference
  - training
  - effort
created: 2025-01-10
updated: 2025-11-21
demo: true
What_It_Is: Scale
Type: Training Notes
sylvics-up: "[[00. 🌿 Health & Body Masterpage]]"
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
    icon: 🗓️
    label: Last checked
    key: updated
    type: date
    subFormula: "const v=p.updated; if(!v||/^(Receipt|Keepsake)$/i.test(String(p.What_It_Is||''))) return ''; const d=new Date(typeof v==='string'?v.slice(0,10)+'T12:00:00':v); if(isNaN(d.getTime())) return ''; const now=clock&&clock.now?clock.now():new Date(); const m=Math.floor((now.getTime()-d.getTime())/(30.44*864e5)); const t=m<1?'This month':m===1?'A month ago':m<12?m+' months ago':(m<24?'Over a year ago':Math.floor(m/12)+' years ago'); const goes=!p.What_It_Is||/^(Rules|Summary|Agreement|Settings|Dates|List|Checklist|Data guide|Record|Reference)$/i.test(String(p.What_It_Is)); return m>=6&&goes?'<span style=\"color:#f59e0b\">'+t+' · worth a re-check</span>':t;"
    hideZero: false
  - color: "#e5e7eb"
    icon: 🧭
    label: Life area
    key: Life_Area_Card
    type: formula
    formula: "const me=(p.file&&p.file.path)||''; const segs=me.split('/'); const i=segs.findIndex((x)=>/Reference Library$/.test(x)); if(i<0) return ''; const fo=app.vault.getAbstractFileByPath(segs.slice(0,i+2).join('/')); const mp=fo&&fo.children&&fo.children.find((c)=>c.extension==='md'&&/^00\\./.test(c.basename)); const c0=mp&&app.metadataCache.getFileCache(mp); const fm=c0&&c0.frontmatter; const l=String((fm&&fm.Life_Area)||'').replace(/^.*?\\[\\[|\\]\\].*$/g,'').split('|')[0]; const f=l?app.metadataCache.getFirstLinkpathDest(l,mp.path):null; if(!f) return ''; const n=String((f.parent&&f.parent.name)||f.basename).replace(/^\\d+\\.\\s*/,''); return { html: n+' ↗', link: f.path };"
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
---

```sylvics-view
EntityDashboardHero
```

## 📌 In short
[[Bram Keller]] writes an effort number next to every working set, from one to ten, meaning *how many more could you have done*. It took me a summer to stop lying about it in both directions. This is what the numbers mean in practice, in his gym, for me.

## 🛠️ The reference
1. **Six.** Four or more left. A warm-up that happens to have plates on it.
2. **Seven.** Three left, and the last rep looked like the first. *Most of your year should live here*, he says, and most of mine does.
3. **Eight.** Two left. The bar slows a little on the final rep. Block three was mostly eights.
4. **Nine.** One left, and I would not bet money on it. Testing week singles were nines by his call, not mine.
5. **Ten.** Nothing left. I have never been asked for one. His reason: a ten teaches the body to grind, costs a week, and tells him nothing a nine does not. *Leave one in the tank.*

How I check myself: after the set, before I look at him, I say the number out loud. Then he says his. In 2023 we were two apart; now it is usually the same number or half a point.

The scale is also why he distrusts a calculated maximum. [[📐 Estimated one-rep maximum]] turns a set of five into a single on paper, and he will let me write it down, but only a lifted bar goes on the whiteboard.

## ⚠️ Watch out
- A seven on four and a half hours of sleep is a nine. I say so before the first set, not after it.
- The number describes the set, not me.
- His usage. Other coaches count differently.

## 🔗 Related
- [[Bram Keller]]: his scale and his pencil.
- [[📐 Estimated one-rep maximum]]: the sum I do with a set and its effort number.
