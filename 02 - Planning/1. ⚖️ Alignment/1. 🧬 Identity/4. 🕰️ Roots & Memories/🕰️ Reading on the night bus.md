---
type: memory
date: "1998-11"
syl-icon: 🚌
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
  I was seven. On the nights Mum had the evening shift at the library, I went with her after school and did my homework at the round table in the children's corner, and then we caught the **23:10** home.

  It was November, so it had been dark for hours. The bus had strip lights that made everything yellow, including the pages. I sat by the window with whatever I had been allowed to take out that evening and Mum sat on the aisle side with her bag on her knees and her eyes shut, not asleep.

  The driver was the same man most nights. If we were not at the stop when he came round the corner by the bakery, he waited. I do not think it was policy. Once he waited long enough that a man at the back complained, and the driver said, without turning round, *she's the librarian*, as if that settled it. It did.

  I remember the feeling more than any single book: the engine, the yellow light, [[Agnes Castellan]] next to me being exactly as tired as she was and no more, and the certainty that the bus would be there.
lesson: |-
  That steadiness is something people do for each other, quietly, and mostly without being thanked. Mum turned up for every shift. The driver waited. Nobody made a speech.

  Also that I read best in transit, under bad light, with someone I love half asleep beside me. This is still true on the 07:42 to [[🏙️ Averley]].
impact: |-
  - Twenty pages in bed is the grown-up version of this, and [[🎯 Finish 16 books and keep notes on the ones that matter]] is what it adds up to in a year.
  - It is the earliest thing I can find underneath [[🧭 Steadiness]], and it is the reason that value has my mother's face and not a slogan.
  - It belongs with [[🕰️ Saturdays behind the library desk]]: the desk was her day, the bus was how it ended.

  I have never told Mum about the driver. I think she knows.
forged_values:
  - "[[🧭 Steadiness]]"
  - "[[🧭 Stay curious]]"
  - "[[🧭 Kinship]]"
forged_beliefs:
  - "[[🧠 My evenings are mine to spend on purpose]]"
Centered_Title: true
Immersive_Header: Standard
Minimal_Setup: false
created: 2025-01-12
updated: 2025-01-12
demo: true
with:
  - "[[Agnes Castellan]]"
---

```sylvics-view
EntityDashboardHero
```
