---
Status: Active
Subtitle_Key: Focus_Area
Role: Mentors me
Focus_Area: Strength, and patience with a slow system
Last_Session: 2025-11-29
Next_Milestone: "Block one of 2026 starts in January: new numbers on the whiteboard"
Outcome: Squat 72.5 to 85 kg, deadlift 95 to 115 kg, bench 42.5 to 50 kg, in a year with an injured finger in the middle of it.
Core_Value: "[[🧭 Steadiness]]"
Person: "[[Bram Keller]]"
Background: |-
  [[Bram Keller]] has coached me at Foundry Barbell since June 2023. He is 45, a former rower, and writes programmes in pencil because, he says, a programme you cannot rub out is a contract.

  I pay him for programmes. What I get is **principles**, and they have leaked into everything else.

  **The three I use outside the gym**
  1. **Boring works.** The same lifts on the same days for twelve weeks. No variety for its own sake. I run the newsletter this way now and it has stopped being hard to start.
  2. **Leave one in the tank.** Finish a set knowing you had another repetition. The first time I applied it to a working week I thought I was being lazy. I was being repeatable.
  3. **The date goes on the whiteboard.** A personal best is written up with the date, in his capitals, where everyone can see. Not the lifter's name. The date. *It happened on a day*, he says, *so it can happen on another one*.

  **What he did this year**
  When the finger went in March he rewrote block two in one evening: straps for deadlifts, nothing that hangs, more legs than I wanted. In June I asked to test and he refused. I was annoyed for a week. He was right for the whole of [[📂 Three strength blocks]].

  He will not discuss anything he has not seen. I film a lift, he watches it twice and says one thing. See [[♦️ Barbell technique]].

  **What I promised**
  - Turn up on Monday whether or not Monday deserves it
  - Film one lift a month and send it without commentary
  - Tell him about any pain on the day, not three weeks later
  - Do not test in June. Do not ask again
  - **Still open:** Write my own warm-up for January and let him rub it out
sylvics-up: "[[0. Service & Altruism Masterpage]]"
sylvics-fullscreen: true
cssclasses:
  - dashboard
  - sylvics-dashboard
  - transparent-bg
syl-icon: 🏋️
Header_Schema:
  - color: '#c084fc'
    icon: 🤝
    label: Role
    key: Role
    type: select
    options:
    - Mentors me
    - I mentor
    - Two-way
    formula: ''
    folder: ''
    hideZero: false
    subFormula: 'const st = String(p.Status || ''''); const v = p.Person; const t = String((v && v.path) || (Array.isArray(v) ? v[0] : v) || '''').replace(/^.*?\[\[|\]\].*$/g, '''').split(''|'')[0].trim(); const out = []; if (st) out.push(st); if (t) out.push(''<a data-href="'' + t.replace(/"/g, ''&quot;'') + ''" style="color: inherit; text-decoration: underline dotted; cursor: pointer;">contact note ↗</a>''); return out.join('' · '');'
    subFields:
    - key: Status
      label: Status
      type: select
      options:
      - Active
      - Paused
      - Past
    - key: Person
      label: 'Contact note, as a link: [[Name]]'
      type: text
    subTitle: Status and contact
  - color: '#e5e7eb'
    icon: 📅
    label: Last session
    key: Last_Session
    type: formula
    options: []
    formula: 'const L = Array.isArray(p.Session_Logs) ? p.Session_Logs : []; const iso = (x) => String(x && x.toISODate ? x.toISODate() : (x || '''')).slice(0, 10); const ds = L.map((l) => iso(l && l.date)).filter((d) => /^\d{4}-\d{2}-\d{2}$/.test(d)).sort(); const d = ds.length ? ds[ds.length - 1] : iso(p.Last_Session); return d ? window.moment(d).format(''D MMMM YYYY'') : ''--'';'
    folder: ''
    hideZero: false
    subFormula: 'const L = Array.isArray(p.Session_Logs) ? p.Session_Logs : []; const n = L.length; return n ? n + (n === 1 ? '' session logged'' : '' sessions logged'') : ''nothing logged yet'';'
  - color: '#e5e7eb'
    icon: 🧭
    label: Core Value
    key: Core_Value
    type: folder_select
    options: []
    formula: ''
    folder: 02 - Planning/1. ⚖️ Alignment/1. 🧬 Identity/2. 🧭 Values & Virtues
    hideZero: true
Dashboard_Layout:
  - color: '#c084fc'
    icon: 📋
    label: Overview
    key: ''
    type: tab_marker
    folder: ''
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: '#c084fc'
    icon: 🚩
    label: NEXT
    key: Next_Milestone
    type: textarea
    folder: ''
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
    autoHeight: true
    plainFrame: true
  - color: '#c084fc'
    icon: 🏁
    label: WHAT CAME OF IT
    key: Outcome
    type: textarea
    folder: ''
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
    autoHeight: true
    plainFrame: true
  - color: '#c084fc'
    icon: 📜
    label: BACKGROUND
    key: Background
    type: textarea
    folder: ''
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    autoHeight: true
    plainFrame: true
  - color: '#c084fc'
    icon: 🗓️
    label: Log
    key: ''
    type: tab_marker
    folder: ''
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: '#c084fc'
    icon: 🗒️
    label: SESSIONS
    key: Session_Logs
    type: curiosity_log
    folder: ''
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    placeholder: What happened in this session? (Press Enter to save)
  - color: '#c084fc'
    folder: ''
    options: &id001 []
    options2: &id002 []
    hideZero: false
    allowCreate: true
    icon: 📓
    label: IN THE JOURNAL
    key: ''
    type: journal_mentions
    width: 100%
    byName: true
    viaKey: Person
    hideEmpty: true
  - color: '#c084fc'
    icon: 🔗
    label: Links
    key: ''
    type: tab_marker
    folder: ''
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: '#c084fc'
    folder: ''
    options: *id001
    options2: *id002
    hideZero: false
    allowCreate: true
    icon: 🧷
    label: MENTIONED HERE
    key: ''
    type: mentioned_here
    width: 100%
    hideEmpty: true
  - color: '#c084fc'
    icon: 📚
    label: RESOURCES SHARED
    key: Resources_Shared
    type: resource_grid
    folder: ''
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: '#c084fc'
    icon: 🔗
    label: LINKED FROM
    key: ''
    type: linked_from
    folder: ''
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    hideEmpty: true
    fill: true
  - color: '#c084fc'
    icon: ⏹️
    label: END OF TABS
    key: ''
    type: end_tabs
    folder: ''
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Dashboard_Header_Color: "#c084fc"
Strip_Emojis: true
Inherit_Blueprint: ""
Session_Logs:
  - date: "2025-11-29 10:00"
    text: "Review after testing week. Three dates on the whiteboard: 17, 19 and 21 November. He let me look at them for about four seconds and then asked what I want from January. I said: the same, but boring."
  - date: "2025-11-05 07:50"
    text: Booked the testing week. He asked how the hand is. I held it up. He looked at it like a builder looking at a wall.
  - date: "2025-09-01 07:00"
    text: Block three begins. Pull-ups return at sets of three. He wrote 'patience' at the top of the sheet, in pencil, and underlined it.
  - date: "2025-06-16 07:55"
    text: "His call: no max testing until the grip is ready. I argued that the legs are ready. He said the legs are attached to the hands."
  - date: "2025-04-07 07:00"
    text: "Block two, rewritten around the finger. Straps, no hanging, presses and squats. He handed me the sheet and said: this is not a worse block, it is a different one."
  - date: "2025-02-03 07:45"
    text: "Filmed the squat for him. One comment: the bar path is honest, the depth is optimistic."
  - date: "2025-01-06 07:00"
    text: "First squat day of the new block: 72.5 kg for fives. The day before his birthday, so there was coffee owed."
Resources_Shared:
  - "[[📂 Three strength blocks]]"
  - "[[🏋️ Block 1 - Lower A, squat day]]"
  - "[[📱 Strength basics|The hip hinge with a broomstick]]"
  - "[[🧠 My body is a slow system with long delays]]"
Resources_Shared_Urls: []
Dashboard_Prefix: MENTORSHIP
Dashboard_Prefix_Color: "#e9d5ff"
created: 2025-01-06
updated: 2025-11-29
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
