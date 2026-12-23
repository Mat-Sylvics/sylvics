---
type: memory
date: "2022-08"
syl-icon: 🗑️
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
  An August night in 2022. Jonas was away, it was too warm to sleep, and I was supposed to be writing something for work that I had been not writing for a week.

  Instead I opened my notes. System two: deep folders, four levels down in places, a year and a half of material. About **600 notes**. And I looked at the folder tree and decided, with total clarity, that it was *wrong*. The top level was by topic and it should have been by project. Nothing could be found because of this. Everything would be findable once it was fixed.

  I did not move the notes. Moving them would have taken days. At about one in the morning I selected the lot and deleted them, so that I could start clean, and emptied the bin so that I could not change my mind. It felt like opening a window.

  **The next morning** it felt like the first minute after sending an email to the wrong person. I made coffee and sat in front of an empty, correctly structured set of folders and understood that I could not remember what had been in most of those notes, which meant either that they had not mattered or that I had just thrown away the only copy of what I knew. I still do not know which.

  The work thing was still unwritten. It took another four days.
lesson: |-
  The folder structure was not the problem. The paragraph I was avoiding was the problem, and I destroyed a year and a half of notes rather than write it.

  I would like to say I learned this in August 2022. I built two more systems first.

  Would I do it again? **No.** Only the lesson is worth keeping, and it could have been had for less than six hundred notes.
impact: |-
  - It is the worst exhibit in [[🧠 The tool is never the problem]].
  - It is filed in the decision log, retrospectively and with an honest quality rating: [[📜 Delete system two and start again]].
  - When I abandoned [[📂 Rebuild my notes system, attempt four]] in November 2024, this night was what I thought about.
  - On 5 January 2025 it became a rule: [[📜 Use this system for ninety days without changing it]]. No deletions, no restructuring, a list for itches. And that evening I finally wrote down what the rebuilding had been for: [[🕯️ What I was avoiding by rebuilding]].
  - It belongs in the file on [[🧭 Efficiency]], the value I held that summer: I deleted the whole to tidy a part, at one in the morning, and called it saving time.
forged_values:
  - "[[🧭 Finish]]"
  - "[[🧭 Independence]]"
  - "[[🧭 Efficiency]]"
forged_beliefs:
  - "[[🧠 The tool is never the problem]]"
  - "[[🧠 The right system will fix my follow-through]]"
Centered_Title: true
Immersive_Header: Standard
Minimal_Setup: false
created: 2025-01-05
updated: 2025-04-05
demo: true
with:
  - "[[Jonas Reuter]]"
---

```sylvics-view
EntityDashboardHero
```
