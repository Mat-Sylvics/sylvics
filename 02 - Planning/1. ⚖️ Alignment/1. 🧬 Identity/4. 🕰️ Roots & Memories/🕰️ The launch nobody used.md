---
type: memory
date: "2021-09"
syl-icon: 📉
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
  We shipped it in September 2021. A carrier onboarding wizard for Halden Flow: nine months of work, seven screens, a step for every situation a customer had ever described to me. I had a spreadsheet of requests and every row was green.

  Someone bought a cake. I remember that it was lemon, and that I checked the usage dashboard on my phone under the table while Dov said kind things. In the first week there were four users. **In the first quarter there were eleven.** I knew two of them personally.

  Nobody was unkind about it. That was the difficult part: there was no row, no post-mortem, just a product that existed and that carriers went on not using, because they already had a person they rang.

  A few weeks later [[Anouk Visser]], who sat two desks away then, took me for a walk along the dock road at lunch. She did not say it was fine. She asked which single screen of the seven a carrier would actually have missed, and I said the third, immediately, and then we walked for a while without talking.
lesson: |-
  I had mistaken *writing down everything customers said* for listening to them. Nobody had asked me to choose, so I had not chosen, and not choosing had cost nine months.

  The smaller lesson, which took longer: I could have known in week three. One carrier, one screen, one Tuesday.
impact: |-
  It is the origin of piloting small. In October 2024, when Priya wanted three pilot customers for coverage, I argued for one and for depth: [[📜 Pilot with one customer before three]]. That pilot was [[📂 Exceptions Inbox pilot with Kestrel Cargo]], and what it found (a list too long to be useful) is the reason the Exceptions Inbox has triage at all.

  It is also why [[🧠 A finished small thing beats an unfinished big one]] is a belief and not a slogan. I paid for it.

  Seven screens where one would have been enough. It took until April 2025, and a book about money, before I put that word on my list: [[🧭 Enough]].
forged_values:
  - "[[🧭 Finish]]"
  - "[[🧭 Candour]]"
  - "[[🧭 Efficiency]]"
  - "[[🧭 Enough]]"
forged_beliefs:
  - "[[🧠 A finished small thing beats an unfinished big one]]"
  - "[[🧠 Numbers are an argument, not an answer]]"
  - "[[🧠 Being busy means being useful]]"
Centered_Title: true
Immersive_Header: Standard
Minimal_Setup: false
created: 2024-12-30
updated: 2025-04-13
demo: true
with:
  - "[[Priya Raman]]"
  - "[[Dov Almasi]]"
  - "[[Anouk Visser]]"
---

```sylvics-view
EntityDashboardHero
```
