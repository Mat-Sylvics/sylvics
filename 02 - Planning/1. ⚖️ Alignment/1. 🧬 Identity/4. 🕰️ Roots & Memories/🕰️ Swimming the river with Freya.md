---
type: memory
date: "2004-08"
syl-icon: 🏊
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
  August 2004. We were thirteen and it had been hot for a fortnight.

  [[Freya Nilsen]] decided we would swim across. Not at the Steps, where everyone went in and where our mothers could see us from the bank, but *from* the Steps, all the way over. It is not a wide river at [[🏙️ Averley]]. At thirteen it was the Channel.

  She went first, as she has in everything since. I followed because the alternative was standing there. The middle was colder than the edges and the current took us further down than we had allowed for, so that we came out on the far bank a good way below where we had aimed, among cows.

  It was only then that we worked out where our shoes were.

  The bridge was a mile upstream. We walked it barefoot, in swimming costumes, through a field margin that was **entirely nettles**. Freya narrated the whole thing as a nature programme. By the bridge we were laughing too hard to walk in a straight line, and by the time we got back to [[🌳 The Steps at Averley]] our legs looked like maps.

  Mum put vinegar on them. She did not ask and we did not say.
lesson: |-
  That the best days tend to contain one decision that was not thought through, made by someone else, whom I trusted. And that I will follow Freya into most things, which she knows.

  It is a memory about [[🧭 Kinship]] more than about swimming. She lives in Toronto now, six hours behind, and the friendship runs on ten-minute voice notes. On 27 December we still go in at the Steps. Briefly.
impact: |-
  - It is why [[Freya Nilsen]] is on the short list, and why a ten-minute voice note recorded on a walk counts as turning up: [[🔹 Call or write to someone I love]].
  - It is the oldest evidence I have for [[🧠 Asking is not the same as demanding]]. She did not ask whether I wanted to cross. She said *come on*, and I have been grateful for twenty years. Being asked into something is a gift, and for a long time I refused to hand it to anyone else. That refusal had a name and the top place on my list: [[🧭 Independence]].
  - It is the measure I use for a good day with a friend: one plan, badly made, and nobody keeping score of whose idea it was.

  Our legs took a week to stop itching. Neither of us has ever suggested it was a mistake.
forged_values:
  - "[[🧭 Kinship]]"
  - "[[🧭 Independence]]"
forged_beliefs:
  - "[[🧠 Asking is not the same as demanding]]"
Centered_Title: true
Immersive_Header: Standard
Minimal_Setup: false
created: 2025-01-26
updated: 2025-12-27
demo: true
with:
  - "[[Freya Nilsen]]"
---

```sylvics-view
EntityDashboardHero
```
