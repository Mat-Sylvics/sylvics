---
type: memory
date: 2023-11-02
syl-icon: 💪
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
    emptyText: Add a photo from that time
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
  November 2023, a Friday, the 07:00 session at [[🏋️ Foundry Barbell]]. I had started with [[Bram Keller]] in the January, unable to hang from the bar for ten seconds, and for **eleven months** the programme had contained some version of the same line in pencil: bands, negatives, hangs, rows. Boring works, he said, roughly once a week.

  That morning he took the band off the rack and put it back on its hook and said *try one*.

  I did not think it would go. I pulled, and somewhere around the point where it had always stopped it did not stop, and my chin was over the bar, and I was so surprised that I forgot to come down under control.

  Jamila clapped from the next platform. Bram shook my hand, properly, the way you would shake the hand of someone who had passed an exam. Then he went to the whiteboard by the chalk bucket, where the gym's firsts go, and wrote my name and the date.

  I went to work with chalk on my sleeve and told nobody until lunch.
lesson: |-
  Eleven months is how long it took. Not three, which is what I had assumed, and not never, which is what I had believed by August. The body keeps a slower calendar than I do.

  And the thing Bram understands about people: **the date goes on the whiteboard.** A finished thing should be written down somewhere other people can see it.
impact: |-
  It is the evidence underneath [[💭 I am stronger than last year]], and the reason [[🎭 The Steady Lifter]] exists as a self and not as an ambition. It was on my bucket list, and it is ticked: [[⭐ Do one pull-up]].

  In 2025 the same patience was written into [[📂 Three strength blocks]]. No pull-ups at all from March to September because of the finger, and then seven by the end of the year. On 21 November the whiteboard got another date.

  What Bram has been to me since that handshake has a page of its own: [[🎓 Mentorship with Bram Keller]]. Two of his three sentences are in this memory.
forged_values:
  - "[[🧭 Steadiness]]"
  - "[[🧭 Finish]]"
  - "[[🧭 Rest]]"
forged_beliefs:
  - "[[🧠 My body is a slow system with long delays]]"
  - "[[🧠 Money is saved in boring months]]"
Centered_Title: true
Immersive_Header: Standard
Minimal_Setup: false
created: 2025-01-06
updated: 2025-11-21
demo: true
with:
  - "[[Bram Keller]]"
---

```sylvics-view
EntityDashboardHero
```
