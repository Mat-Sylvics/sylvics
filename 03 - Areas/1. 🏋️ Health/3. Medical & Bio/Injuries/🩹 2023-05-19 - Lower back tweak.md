---
syl-icon: 🩹
sylvics-up: "[[🩹 0. Injuries Masterpage]]"
sylvics-fullscreen: true
cssclasses:
  - dashboard
Type: Injury
Date: 2023-05-19
Name: Lower back tweak
Status: Resolved
Resolved_Date: 2023-06-12
Severity: 4
Rehab: "[[🦾 Lower back return to lifting]]"
Incident_Log:
  - date: 2023-05-19
    time: "18:50"
    text: "Fifth month of lifting on my own from a programme off the internet. Last set of the [[🏋️ Deadlift]] at 70, fourth rep, back rounded like a cat and something on the lower right side went tight and stayed tight."
  - date: 2023-05-20
    time: "08:00"
    text: "Could not put my own socks on. [[Jonas Reuter|Jonas]] did it with more ceremony than was needed."
  - date: 2023-05-24
    time: "19:00"
    text: Walking is fine and helps. Sitting through the Wednesday planning meeting was the worst part of the week.
  - date: 2023-06-02
    time: "18:30"
    text: "First session at [[🏋️ Foundry Barbell]]. [[Bram Keller]] watched me lift an empty bar for twenty minutes and then handed me a broomstick."
  - date: 2023-06-12
    time: "07:10"
    text: Deadlifted 40 for fives with a flat back and no opinion from the right side. Calling it done.
  - date: 2025-01-11
    time: "10:00"
    text: "Filing this in the new vault, so for the record, what I changed: I found a coach. That is the whole entry, really. The tweak was gone in three and a half weeks. What stayed was the discovery that I had been lifting for five months with nobody looking at me, and that a number going up on a spreadsheet had felt like evidence of doing it right. So: [[Bram Keller]] from 2 June 2023, three mornings a week, programmes in pencil; the hinge drills from [[🦾 Lower back return to lifting]] before every deadlift session, to this day; and no rep I would be embarrassed to show him on video."
Header_Schema:
  - color: "#ef4444"
    icon: 🚦
    label: Status
    key: Status
    type: select
    options:
      - Active
      - Monitoring
      - Rehab
      - Resolved
    formula: ""
    folder: ""
    hideZero: false
    colors:
      Active: "#f87171"
      Rehab: "#fb923c"
      Monitoring: "#fbbf24"
      Resolved: "#34d399"
  - color: "#e5e7eb"
    icon: 🌡️
    label: Severity
    key: Severity
    type: number
    options: []
    formula: ""
    folder: ""
    hideZero: false
    max: 5
    colors:
      "1": "#86efac"
      "2": "#bef264"
      "3": "#fbbf24"
      "4": "#fb923c"
      "5": "#f87171"
  - color: "#e5e7eb"
    icon: 📅
    label: Date
    key: Date
    type: date
    options: []
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: ✅
    label: Resolved
    key: Resolved_Date
    type: date
    options: []
    formula: ""
    folder: ""
    hideZero: false
    whenLabel:
      key: Status
      match: Monitoring|Rehab
      label: Quiet since
      icon: 🌙
  - color: "#e5e7eb"
    icon: ⏳
    label: Lasted
    key: Lasted
    type: formula
    options: []
    formula: "const m = window.moment; const d = v => { const s = String(v && v.toISODate ? v.toISODate() : (v || '')).slice(0, 10); return /^\\d{4}-\\d{2}-\\d{2}$/.test(s) ? s : ''; }; const done = /resolved/i.test(String(p.Status || '')); const s = d(p.Date); const e = (done && d(p.Resolved_Date)) || (window.SylvicsToday ? window.SylvicsToday() : (m ? m().format('YYYY-MM-DD') : '')); if (!m || !s || !e || e < s) return '--'; const n = m(e, 'YYYY-MM-DD').diff(m(s, 'YYYY-MM-DD'), 'days'); if (n < 14) return n === 1 ? '1 day' : n + ' days'; if (n < 63) return Math.round(n / 7) + ' weeks'; const mo = Math.round(n / 30.44); return mo === 1 ? '1 month' : mo + ' months';"
    folder: ""
    hideZero: false
    whenLabel:
      key: Status
      match: Active|Rehab|Monitoring
      label: So far
  - color: "#e5e7eb"
    icon: 🦾
    label: Rehab Protocol
    key: Rehab
    type: folder_select
    options: []
    formula: ""
    folder: 03 - Areas/1. 🏋️ Health/3. Medical & Bio/Recovery Protocols
    hideZero: true
Dashboard_Layout:
  - color: "#ef4444"
    icon: 🗒️
    label: INCIDENT LOG
    key: Incident_Log
    type: observation_logs
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    order: asc
    dayFrom: Date
    dayUntil: Resolved_Date
  - color: "#ef4444"
    icon: 📓
    label: IN THE JOURNAL
    key: ""
    type: journal_mentions
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    byName: true
    since: Date
    hideEmpty: true
  - color: "#ef4444"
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
    slimEmpty: true
Strip_Emojis: true
Dashboard_Header_Color: "#ef4444"
tags:
  - health
  - injury
Dashboard_Prefix: INJURY
Dashboard_Prefix_Color: "#fca5a5"
Centered_Title: true
Title_Without_Date: true
Immersive_Header: Standard
Minimal_Setup: false
created: 2025-01-11
updated: 2025-01-18
demo: true
cover: "[[2023-05-19 - Lower back tweak Cover.png]]"
aliases:
  - "lower back"
  - "back tweak"
---

```sylvics-view
EntityDashboardHero
```
