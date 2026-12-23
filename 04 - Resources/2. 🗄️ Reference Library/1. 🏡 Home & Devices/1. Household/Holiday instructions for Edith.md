---
cssclasses:
  - reference-theme
ContentType: Reference
URL: ""
Favorite: true
tags:
  - Reference
  - reference
  - household
  - pallet
  - holiday
created: 2025-05-16
updated: 2025-12-23
demo: true
What_It_Is: How-to
Type: Household
sylvics-up: "[[00. 🏡 Home & Devices Masterpage]]"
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
The one page left on the kitchen table before every trip for [[Edith Brouwer]], who has the spare key and needs none of it, but likes a list she can correct. First printed on 16 May, the night before Lisbon. Reprinted for Slovenia, Hamburg and Christmas with the dates changed and her amendments typed in.

## 🛠️ The reference
**Pallet**
- [ ] Morning and evening: **one pouch each time**, the fish ones, from the labelled shelf in the bottom cupboard ([[📦 Cat food]]). There are twenty
- [ ] A handful of dry food in the small bowl. She will act as if it were an insult and eat it by noon
- [ ] Fresh water in both bowls, kitchen and hall
- [ ] Litter tray once a day. Bags are under the sink
- [ ] She may sit on the window shelf. She may not go on the balcony
- [ ] If she hides, she is sulking, not ill. If she does not eat for a whole day, please ring us, and the vet's number is on the fridge

**Plants**
- [ ] Balcony twice a week, more if it is hot: [[🔄 Water the balcony]]. The can is by the balcony door
- [ ] Thyme and rosemary: a little. Mint: as much as you like, it cannot be drowned
- [ ] The plant on the bookshelf: once, halfway through, half a glass

**Post and the flat**
- [ ] Post on the hall table, parcels too
- [ ] **The kitchen cold tap sticks.** Turn it past the stiff point; it is not broken, and it will not come off in your hand
- [ ] Bins go down on Thursday evening if you are passing. If not, they will wait
- [ ] Heating: leave it as it is

**Us**
- [ ] Both our numbers are on the fridge. Any hour is fine
- [ ] We are back on the date at the top of the printed page

## ⚠️ Watch out
- Edith's amendments so far: *one pouch, not one and a half*; *the mint wants cutting, not watering*; and a note that the cat has been told the rules.
- Count the pouches before leaving. Two a day, plus four spare.
- Bring something back. Tinned sardines from Lisbon went down well, and she shared them with half the building.
- She waters more than I do and the plants are better for it. Do not correct her list.

## 🔗 Related
- [[Edith Brouwer]]: the neighbour with the spare key, and the list's real editor
- [[📦 Cat food]]: the pouches to count before leaving
- [[🔄 Water the balcony]]: the chore she takes over, and improves
- [[Pallet's vet and vaccination record]]: what to hand over if the vet is ever needed while we are away
- [[✈️ Lisbon and Sintra in May]]: the trip the page was first printed for
