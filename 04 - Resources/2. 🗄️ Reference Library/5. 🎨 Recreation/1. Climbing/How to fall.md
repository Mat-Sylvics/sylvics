---
cssclasses:
  - reference-theme
ContentType: Reference
URL: ""
Favorite: true
tags:
  - Reference
  - reference
  - climbing
  - falling
  - safety
created: 2025-01-04
updated: 2025-03-16
demo: true
What_It_Is: How-to
Type: Climbing
sylvics-up: "[[00. 🎨 Recreation Masterpage]]"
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
Notes from the falling clinic at [[🏋️ Chalkline Climbing]], as Dario Conti teaches it. I sat through it on 22 October 2022 with my right foot in a brace, two weeks after [[🩹 2022-10-08 - Right ankle sprain]], taking notes from the edge of the mat like a journalist. I did the drills myself six weeks later. **Falling is a skill and I had been treating it as an event.**

## 🛠️ The reference
1. **Decide before you leave the ground.** Look at the landing. Is the mat there, is it flat, is anybody standing on it, is there a gap between two mats. If the answer to any of that is bad, fix it or pick another problem.
2. **Climb down when you can.** Most of my falls were from the top, after the hard part, because I had not planned how to leave. Downclimb on the big holds of any colour.
3. **If you are coming off, come off.** Push away a little so that you are clear of the holds below, and look where you are going.
4. **Land on both feet, about hip width, knees soft.** Not stiff, not on one leg, not on tiptoe. One leg is how the ankle happened.
5. **Keep going down.** Let the knees fold, sit, and roll onto your back. The mat is for rolling on. Dario's word for it is *melt*.
6. **Arms in.** Hands across the chest or out in front. *Never* reach behind to catch yourself: a wrist is not a landing gear.
7. **Chin to chest** so the head does not whip back when the roll finishes.
8. **Get off the mat.** Somebody else is above it.

**The drills, in the order he runs them**

- Standing on the mat: sit, roll, arms in. Ten times, until it is dull.
- From the first hold, feet at knee height. Then waist height. Then stop, because that is enough for one evening.
- From a slab, where you slide instead of drop: push off, turn slightly, same landing.
- Last: falling when you did not choose to, with a partner calling *off* at random.

## ⚠️ Watch out
- Notes for me from one clinic, not instruction for anybody else. Dario runs it on the first Sunday of the month and it is the best ten euros in the building.
- On an overhang you swing out and land on your back. Different fall: the feet are not coming first and you should not try to make them.
- Spotting indoors mostly means keeping people off the mat. [[Caleb Ostrow]] explains all of this with physics. The physics is correct and does not help in the air.
- I re-read this on 16 March 2025, the day after the finger, to check whether I had fallen badly. I had not fallen at all. Different lesson.

## 🔗 Related
- [[🏋️ Chalkline Climbing]]: where the clinic runs.
- [[🩹 2022-10-08 - Right ankle sprain]]: why I was sitting on the edge of the mat in a brace.
- [[Caleb Ostrow]]: the physics, on request.
