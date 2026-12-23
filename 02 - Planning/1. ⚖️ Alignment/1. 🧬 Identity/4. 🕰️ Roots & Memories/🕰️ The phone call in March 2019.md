---
type: memory
date: "2019-03"
syl-icon: ☎️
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
  Ines phoned at 06:40. She does not phone at 06:40.

  She said my name and then she said *it's Dad*, and I knew from the order of the words.

  I was in the kitchen of the flat-share. The kettle had not boiled yet. I remember turning it off.

  I was on the 07:42. Mum met me at the door in her coat, as if she had been about to go somewhere.
lesson: |-
  There is no lesson in it. There is what we did afterwards.

  [[Ines Castellan]] made that call so that Mum would not have to, and she was twenty-four. The week after the funeral I rang her on the Sunday evening, for no reason, and then the Sunday after that. It has been most Sundays since. That is all the Sunday call is.
impact: |-
  - The habit: [[🔹 Call or write to someone I love]].
  - [[Agnes Castellan]] and I go up to [[🏛️ Averley Cemetery]] in March and on his birthday. It is on the hill above the port. You can see the cranes.
  - The value this belongs to is [[🧭 Kinship]].
  - The Sunday call is the one hour of my week that has never had to justify itself. It is the oldest working example I have of [[🧭 Rest]], and of [[🧠 Rest does not have to be earned]].
forged_values:
  - "[[🧭 Kinship]]"
  - "[[🧭 Steadiness]]"
  - "[[🧭 Rest]]"
forged_beliefs:
  - "[[🧠 Rest does not have to be earned]]"
Centered_Title: true
Immersive_Header: Standard
Minimal_Setup: false
created: 2025-01-26
updated: 2025-03-30
demo: true
with:
  - "[[Agnes Castellan]]"
  - "[[Ines Castellan]]"
---

```sylvics-view
EntityDashboardHero
```
