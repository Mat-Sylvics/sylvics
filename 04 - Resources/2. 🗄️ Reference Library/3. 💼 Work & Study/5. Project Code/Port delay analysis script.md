---
cssclasses:
  - reference-theme
ContentType: Reference
URL: ""
tags:
  - Reference
  - reference
  - python
  - statistics
  - course-project
  - project-code
created: 2025-10-20
updated: 2025-11-25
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
The script behind [[📌 Statistics II - Project - What predicts vessel delay at Greywater]]. The cleaning ([[📌 Clean the port delay data for the project]]) was planned for a week and took until 4 November. After 18 November it was refitted in an evening, because the cleaning did not have to change.

## 🛠️ The reference
`python "Port delay analysis script.py" data/vessel_calls.csv`, from the `scripts/` folder. Part one cleans and writes `out/greywater_clean.csv`; part two fits one plain regression of arrival delay in hours and writes the residuals. Plot the residuals before you look at the line: Hale wants to see them first.

Field names and their traps: [[Port Authority open vessel-delay data]].

```python
# What it answers: what predicts how late a vessel is at Greywater (Statistics II project).
# Part one cleans the Port Authority's open file; part two fits one plain regression.
# Every cleaning rule prints how many rows it removes. The totals go in the appendix.
# Run: python "Port delay analysis script.py" data/vessel_calls.csv
# Refitted 18-25 Nov 2025 after Hana's catch: the weather is in the model now. The cleaning did not change.

import sys
import numpy as np
import pandas as pd

FORMATS = ["%d/%m/%Y %H:%M", "%m/%d/%Y %H:%M", "%d %B %Y %H:%M"]  # day first, month first, the summer one


def parse_date(text: str):
    """Three formats in one column. This function exists to admit it."""
    for fmt in FORMATS:
        try:
            return pd.to_datetime(text, format=fmt)
        except (ValueError, TypeError):
            continue
    return pd.NaT


def drop(df, mask, why):
    print(f"  dropped {int(mask.sum()):>5} rows: {why}")
    return df[~mask]


# ---- part one: cleaning ----------------------------------------------------
raw = pd.read_csv(sys.argv[1], dtype=str)
print(f"read {len(raw)} rows")
df = raw.copy()
for col in ("scheduled_arrival", "actual_arrival", "berth_time"):
    df[col] = df[col].map(parse_date)

df = drop(df, df[["scheduled_arrival", "actual_arrival"]].isna().any(axis=1), "a date that fits none of the three formats")
df = drop(df, df["berth_time"] < df["actual_arrival"], "berthed before it arrived")
df = drop(df, df.duplicated("call_id", keep="first"), "the same call listed once per berth")
df["vessel_type"] = df["vessel_type"].replace({"Gen. cargo": "general"}).str.lower()
df = df[df["terminal"] == "Greywater"]
print(f"kept {len(df)} Greywater calls")

# the question is the ship being late, not the port being full
df["arrival_delay_h"] = (df["actual_arrival"] - df["scheduled_arrival"]).dt.total_seconds() / 3600
df["length_m"] = df["length_m"].astype(float)  # not gross_tonnage too: they move together
# wind is recorded once a day, at 06:00. My draft left it out and it was doing the work (Hana, 18 Nov).
df["wind_class"] = df["wind_class"].astype(int)
df.to_csv("out/greywater_clean.csv", index=False)

# ---- part two: one line, then the residuals ---------------------------------
X = pd.get_dummies(df[["length_m", "wind_class", "vessel_type"]], drop_first=True).astype(float)
X.insert(0, "const", 1.0)
y = df["arrival_delay_h"].to_numpy()
beta, *_ = np.linalg.lstsq(X.to_numpy(), y, rcond=None)
resid = y - X.to_numpy() @ beta
sigma2 = resid @ resid / (len(y) - X.shape[1])
se = np.sqrt(np.diag(sigma2 * np.linalg.inv(X.T.to_numpy() @ X.to_numpy())))

print("\neffect on arrival delay, hours (95% interval)")
for name, b, s in zip(X.columns, beta, se):
    print(f"  {name:<22} {b:7.2f}  ({b - 1.96 * s:6.2f} to {b + 1.96 * s:6.2f})")
pd.DataFrame({"fitted": X.to_numpy() @ beta, "residual": resid}).to_csv("out/residuals.csv", index=False)
print("\nwrote out/greywater_clean.csv and out/residuals.csv (plot the residuals before the line)")
```

## ⚠️ Watch out
- The first model had a variable in it that was standing in for something else. I did not see it. Hana Kobayashi did, over coffee, in about four minutes. The weather is in the model now.
- Every cleaning rule prints how many rows it removes. Those counts go in the appendix, so nobody has to wonder.
- It answers the question for these fourteen months at this port, and I had to say so on the last slide.

## 🔗 Related
- [[Port Authority open vessel-delay data]]
- [[📌 Statistics II - Project - What predicts vessel delay at Greywater]]
- [[📌 Clean the port delay data for the project]]
