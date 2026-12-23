---
type: memory
date: 1999-06
syl-icon: 🏗️
sylvics-up: "[[🕰️ 0. Roots Masterpage]]"
cssclasses:
  - dashboard
  - sylvics-fullscreen
  - sylvics-memory
Dashboard_Prefix: MEMORY
Dashboard_Color: "#c2410c"
Dashboard_Header_Color: "#f59e0b"
Dashboard_Style: immersive
Header_Schema:
  - color: "#e5e7eb"
    icon: 📅
    label: Date
    key: date
    type: date
    options: []
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: ⏳
    label: How long ago
    key: ""
    type: formula
    options: []
    formula: "if (!p || !p.date) return '--'; const m = window.moment(String(p.date), ['YYYY-MM-DD', 'YYYY-MM', 'YYYY'], true); if (!m.isValid()) return '--'; const y = window.moment().diff(m, 'years'); return y < 1 ? 'This year' : y + (y === 1 ? ' year ago' : ' years ago');"
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 👥
    label: With
    key: ""
    type: formula
    options: []
    formula: "if (!p) return '--'; let w = p.with; if (!w || (Array.isArray(w) && !w.length)) return 'Add who was there'; if (!Array.isArray(w)) w = [w]; const n = w.map(x => String(x && x.path ? x.path : x).replace(/^\\[\\[|\\]\\]$/g, '').split('|')[0].split('/').pop().replace(/\\.md$/, '').split(' ')[0]); return n.length > 3 ? n.slice(0, 3).join(', ') + ' +' + (n.length - 3) : n.join(', ');"
    folder: ""
    hideZero: false
  - color: "#f59e0b"
    icon: ⚓
    label: Shaped
    key: ""
    type: formula
    options: []
    formula: "if (!p) return '--'; const c = v => !v ? 0 : (Array.isArray(v) ? v.length : 1); const a = c(p.forged_values), b = c(p.forged_beliefs); return (a || b) ? a + (a === 1 ? ' value' : ' values') + ' · ' + b + (b === 1 ? ' belief' : ' beliefs') : 'Nothing yet';"
    folder: ""
    hideZero: false
Dashboard_Layout:
  - color: "#f59e0b"
    icon: 📜
    label: STORY
    key: story
    type: textarea
    autoHeight: true
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#f59e0b"
    icon: 💡
    label: LESSON
    key: lesson
    type: textarea
    autoHeight: true
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#f59e0b"
    icon: 🧬
    label: IMPACT
    key: impact
    type: textarea
    autoHeight: true
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#f59e0b"
    icon: ⚓
    label: PEOPLE, VALUES AND BELIEFS
    key: ""
    type: memory_links
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#f59e0b"
    icon: 🖼️
    label: PHOTOS FROM THAT TIME
    key: photos
    type: gallery
    slimEmpty: true
    emptyText: "Add a photo from that time"
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: true
    allowCreate: true
  - color: "#f59e0b"
    icon: 🔗
    label: LINKED FROM
    key: ""
    type: linked_from
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
Dashboard_Prefix_Color: "#d9941c"
tags:
  - memory
Memory_Status: 🟢 Core
story: |-
  I was eight, and on Saturday mornings Dad took me down to the quay while Mum opened the library.

  [[🏙️ Averley]] is a small inland port. Barges, mostly: grain, gravel, scrap, now and then something under a tarpaulin that Dad would not guess at. We sat on a bollard with a flask and watched them unload, and he named every crane. Not their makes. Their numbers, and what was wrong with each one. No. 2 was slow on the slew. No. 6 had a cab door that had to be kicked. No. 4 he spoke about the way other men speak about a difficult uncle.

  He was a crane mechanic and this was his day off, and he spent it looking at cranes. I thought that was normal.

  What I liked was that everything was going somewhere. A barge came in low and left high. The gravel that was on the water at nine was in a lorry by ten. If one crane stopped, the whole quay backed up within the hour, and Dad would stand up before anyone had come to fetch him.

  No. 4 is preserved now: [[🏛️ Crane No. 4]]. The plaque gets one thing wrong and I know which. And one of the photographs in [[🏛️ Averley River Port Museum]] has him in it, at the back, not looking at the camera.
lesson: |-
  That work is a flow, and the interesting part is wherever it stops. I did not have the word *bottleneck* at eight. I had a father who watched the slowest crane.

  The second lesson took twenty-five years to arrive: naming things exactly is a form of respect for them.
impact: |-
  This is where the logistics started. I studied port pricing, spent two years on spreadsheets of late vans, and ended up at [[🏢 Halden Freight Systems]] owning the part of the product that says what has gone wrong today. None of it was a plan. All of it is the quay.

  In May I read [[📕 The Box]] on a terrace in Lisbon within sight of a container terminal, and understood for the first time what had happened to the kind of port he worked in.

  It sits next to [[🕰️ My father's repair notebooks]]: the quay is where he looked, the notebooks are what he wrote down afterwards.
forged_values:
  - "[[🧭 Stay curious]]"
  - "[[🧭 Craft]]"
  - "[[🧭 Kinship]]"
forged_beliefs:
  - "[[🧠 Most problems are structure, not people]]"
Centered_Title: true
Immersive_Header: Standard
Minimal_Setup: false
created: 2025-01-18
updated: 2025-05-25
demo: true
with:
  - "[[Tomas Castellan]]"
---

```sylvics-view
EntityDashboardHero
```
