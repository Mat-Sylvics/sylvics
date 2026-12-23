---
cssclasses:
  - reference-theme
ContentType: Reference
URL: ""
tags:
  - Reference
  - reference
  - web
  - statistics
  - chart
  - project-code
created: 2025-12-03
updated: 2025-12-06
demo: true
What_It_Is: Code
Type: Project Code
sylvics-up: "[[00. 💼 Work & Study Masterpage]]"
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
The final result of [[📌 Statistics II - Project - What predicts vessel delay at Greywater]], for the classmates who asked for it after [[🎫 Last session and project presentations]] on 2 December. Three people asked about the mistake, not the model, so the page leads with the corrected effect and *what this cannot tell you* comes second, at full length. [[Hale Winter]] wrote back one line: that the cleaning counts were the part most projects leave out.

## 🛠️ The reference
Put `delay-effect.svg` (drawn by the [[Port delay analysis script]]) next to the page and open it. No scripts, so it opens from the course's shared folder on anything. The cleaning counts go at the bottom, in plain sentences.

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<title>Vessel delay at Greywater</title>
<!-- 3-6 Dec 2025, for the classmates who asked after the last session. No scripts: it opens from the shared folder on anything.
     The chart is drawn by the port delay analysis script and saved next to this file as delay-effect.svg. -->
<style>
  body { max-width: 38rem; margin: 3rem auto; padding: 0 1rem; font: 17px/1.6 serif; color: #222; }
  figure { margin: 2rem 0; }
  object { width: 100%; display: block; }
  .missing { padding: 2.5rem 1rem; border: 1px dashed #bbb; border-radius: 6px; text-align: center; font: 14px/1.4 sans-serif; color: #888; }
  figcaption, .small { font: 13px/1.4 sans-serif; color: #666; }
</style>
<h1>What predicts how late a vessel is at Greywater?</h1>
<p>Less than my draft said. One effect, smaller, with its range.</p>

<figure>
  <object data="delay-effect.svg" type="image/svg+xml" aria-label="Estimated effect on delay in hours, with 95 percent interval">
    <div class="missing">The chart goes here: <code>delay-effect.svg</code>, drawn by the port delay analysis script.</div>
  </object>
  <figcaption>Fourteen months of open port data. Rows dropped in cleaning are listed below.</figcaption>
</figure>

<h2>The mistake, first</h2>
<p>My draft found one variable that predicted delay strongly. It was moving together with the weather, which I had left out, and the weather was doing the work.
   Hana Kobayashi saw it on 18 November, before the lecturer did. The version above has the wind in it, and the effect that is left is smaller.</p>

<h2>What this cannot tell you</h2>
<p>It describes these fourteen months at this one port. Whatever it shows, it shows for here.</p>
<p>It is about the ship being late (arrival delay), not the port being full (berth delay). The two move together most weeks and mean different things.</p>
<p>The data were observed, not arranged. A regression can say what goes together. It cannot say what to change at the port, and this page does not try.</p>
<p>Wind is recorded once a day, at 06:00. A ship arriving at night is given the morning's wind.</p>

<h2>What was dropped, and why</h2>
<p class="small"><!-- paste the counts the script prints, one sentence per cleaning rule --></p>

<p class="small">Data: Port Vellan Port Authority, open vessel-delay records. Thanks to Hana Kobayashi for the catch.</p>
</html>
```

## ⚠️ Watch out
- The chart is a picture. Anyone who wants the numbers has to ask, and two people did.
- It credits [[Hana Kobayashi]] in one sentence, which is shorter than the catch deserved.

## 🔗 Related
- [[Port delay analysis script]]
- [[📌 Statistics II - Project - What predicts vessel delay at Greywater]]
- [[🎫 Last session and project presentations]]
- [[Hale Winter]]
- [[Hana Kobayashi]]
