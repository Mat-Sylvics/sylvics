---
type: memory
date: "2003-07"
syl-icon: 📓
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
  The first time I saw one properly I was twelve. It was July, the port was quiet, and Dad had brought me into the workshop because Mum was at work and Ines was at a friend's. He was at the bench with a notebook open: hard cover, squared paper, a pencil on a string.

  Four columns, ruled by hand. **Date. Fault. Part. What I would do differently.**

  I asked who he wrote it for. He said the next person, and when I asked who that was he said probably him, in two years, when the same bearing went again and he had forgotten.

  There were eleven of them by the end. After March 2019 they went into a box, and the box came to me, and for six years it sat in the spare room under other boxes.

  On **4 May 2025**, clearing that room to turn it into an office, I finally opened them and read all eleven on the floor. His handwriting gets smaller as the years go on. The last column is the one that got me. It is never an excuse. It is a small instruction to a future person, such as *check the seal before the motor* or *do not trust the gauge on No. 4 in frost*. I cried, which is fine.
lesson: |-
  It was the first notes system I ever saw, and it is still the best one. Four columns, one pencil, no rebuilds in thirty years. Every entry can be understood by someone who was not there, which is the whole test: [[💎 A note is finished when it can be read without its source]].

  And the last column is the point. A record of what happened is a log. A record of **what I would do differently** is how a person gets better at a job.
impact: |-
  - My decision log has his columns. I did not notice until that Sunday. See [[Decision journal template]], and the longer thought in [[🏔️ On what a father leaves]].
  - The card I write each evening, [[🔹 Plan tomorrow's first task]], is the same gesture: a note to the next person, who is me.
  - It is the paternal half of [[🧭 Craft]].
  - On his birthday, 11 February, I play his record: [[🎵 Nocturnes, Op. 9]]. This year the load test failed that afternoon. He would have had a column for that.
  - It belongs beside [[🕰️ Saturday mornings on the Averley quay]]. That one is about what he looked at. This one is about what he did with it afterwards.
  - Eleven notebooks, one format, thirty years. When I am tempted by a fifth system I think of the pencil on its string, which was enough.
forged_values:
  - "[[🧭 Craft]]"
  - "[[🧭 Finish]]"
  - "[[🧭 Enough]]"
forged_beliefs:
  - "[[🧠 The tool is never the problem]]"
  - "[[🧠 I do not know what I think until I have written it]]"
Centered_Title: true
Immersive_Header: Standard
Minimal_Setup: false
created: 2025-05-04
updated: 2025-12-27
demo: true
with:
  - "[[Tomas Castellan]]"
---

```sylvics-view
EntityDashboardHero
```
