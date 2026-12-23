---
type: memory
date: "2001-05"
syl-icon: 📚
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
  By ten I was allowed behind the desk on Saturdays. Not to issue books, which needed the machine, but to stamp the return dates, which needed only a steady hand and an ink pad that left a purple edge on my thumb until Monday.

  There was a right way. The stamp went in the next empty box, square to the lines, date facing the reader. Mum did not explain why. She just turned a slip round and showed me one I had done crooked, next to hers.

  What I remember best is the catalogue. A boy asked for a book on tractors. Mum looked it up, walked to a shelf at the far end without hesitating, and it was not there. She was more upset than the boy. She found it twenty minutes later, misfiled under farming, and corrected the card before she gave it to him.

  *If it says we have it, we have it*, she said. *Otherwise what is the list for.*

  This was at [[🏛️ Averley Public Library]] in [[🏙️ Averley]], where [[Agnes Castellan]] worked for thirty-one years. It still smells the same.
lesson: |-
  **A catalogue is a promise.** A list of things is only worth keeping if what it says is true and can be found. A beautiful index of the wrong shelf is worse than no index.

  I learned it at ten and forgot it for most of my thirties, during which I built four systems that were lovely to look at and could not find a note.

  The grown-up wording of the same test is [[💎 A note is finished when it can be read without its source]]. Hers was shorter.
impact: |-
  It is where [[🧭 Craft]] comes from on my mother's side: care in the part nobody checks. It is also the standard I now hold my own notes to, and the reason I say *the tool is never the problem* with some confidence. The library had card drawers and a date stamp.

  It belongs with [[🕰️ Reading on the night bus]]. Same library, same year or two, same woman.
forged_values:
  - "[[🧭 Craft]]"
  - "[[🧭 Steadiness]]"
forged_beliefs:
  - "[[🧠 The tool is never the problem]]"
Centered_Title: true
Immersive_Header: Standard
Minimal_Setup: false
created: 2025-01-12
updated: 2025-04-21
demo: true
with:
  - "[[Agnes Castellan]]"
---

```sylvics-view
EntityDashboardHero
```
