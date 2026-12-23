---
type: memory
date: "2015-10"
syl-icon: 🖍️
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
  October 2015, my first week in product. I had come from two years of spreadsheets about late vans and I wanted very much to be good at this.

  My first spec was eleven pages. I had worked on it until one in the morning at the kitchen table of [[🏡 Flat-share on College Road]], in the kitchen that never had a door, with a housemate's bike leaning on my chair. It had a background section. It had a glossary.

  [[Leona Abara]] took it home on the Thursday and gave it back on the Friday. She used a red pen, an actual one. Ten and three quarter pages had a single diagonal line through them. On page four **one sentence was circled.**

  I can still see it. It said what the user was trying to do and why they currently could not. Twenty-three words.

  She did not soften it and she did not gloat. She said: *that's the spec. The rest is you being nervous.* Then she asked whether I wanted a coffee, and we went and got one, and she talked about something else entirely.
lesson: |-
  That most of what I write when I am unsure is there to protect me, not to help the reader. And that the kindest edit is the fast, clear one. She gave me the truth on a Friday so that I did not spend the weekend polishing the glossary.

  It was the first time I saw [[🧭 Candour]] done well: early, plain, and followed by a coffee.
impact: |-
  - It is the start of [[♦️ Writing clearly]]. Every issue of the newsletter still loses its first paragraph, and I still hear the pen.
  - Her format for a decision, question, options, recommendation, what would change my mind, is the one I use: [[🧭 One-page decision memo]]. The slip memo of 12 February was one page because of her.
  - Four years later she was the person who told me to go: [[📜 Leave the agency for Halden]].
  - Ten years later, at lunch on 24 July, she circled one sentence again. This time it was a question.
forged_values:
  - "[[🧭 Candour]]"
  - "[[🧭 Craft]]"
forged_beliefs:
  - "[[🧠 I do not know what I think until I have written it]]"
  - "[[🧠 Asking is not the same as demanding]]"
Centered_Title: true
Immersive_Header: Standard
Minimal_Setup: false
created: 2025-01-19
updated: 2025-07-24
demo: true
with:
  - "[[Leona Abara]]"
---

```sylvics-view
EntityDashboardHero
```
