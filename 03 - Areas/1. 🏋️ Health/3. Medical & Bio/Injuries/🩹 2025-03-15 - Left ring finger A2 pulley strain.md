---
syl-icon: 🩹
sylvics-up: "[[🩹 0. Injuries Masterpage]]"
sylvics-fullscreen: true
cssclasses:
  - dashboard
Type: Injury
Date: 2025-03-15
Name: Left ring finger A2 pulley strain
Status: Resolved
Resolved_Date: 2025-09-12
Severity: 5
Rehab: "[[🦾 Finger pulley return protocol]]"
Incident_Log:
- date: 2025-03-15
  time: '12:40'
  text: '[[🏋️ Chalkline Climbing]], volume session with [[Caleb Ostrow|Caleb]], problem fourteen. Small yellow crimp, left hand, feet cut loose, and a pop at the base of the ring finger that I heard as much as felt. No bruise. Sore to press on the palm side. Stopped, iced it with a can from the vending machine and wrote [[✏️ Jot - finger felt a pop on the yellow crimp]] in the changing room.'
- date: 2025-03-16
  time: 09:10
  text: Swollen overnight, stiff, will not close into a fist. Went to my own birthday dinner last night holding a fork like a visitor.
- date: 2025-03-17
  time: 07:00
  text: Skipped the gym. Typing with nine fingers, which is slower than it sounds.
- date: 2025-03-18
  time: 08:20
  text: '[[Miriam Weiss]] pressed along the finger, bent it against resistance, and said probably a pulley, probably not ruptured, and that she was not the person to grade it. Referral written. Did [[📌 Book the physiotherapy assessment]] from the tram home.'
- date: 2025-03-21
  time: 09:00
  text: '[[Ilse Verhoeven]]: mild A2 pulley strain, no bowstringing, no rupture. She explained it with a rubber band round a pencil and sent [[📱 Climbing technique|How a finger pulley works]] afterwards. Six weeks without crimping, months before full load. Fifty-five euros.'
- date: 2025-03-22
  time: '20:30'
  text: Watched [[🍿 Free Solo]] with a taped finger and mixed feelings.
- date: 2025-03-29
  time: '13:30'
  text: 'First session back on the wall: slabs only, taped, open hand.'
- date: 2025-04-04
  time: '11:00'
  text: Swelling down, measured with a tape and written in her file. [[🎒 Loading pin and plates|Loading pin]] from today, 2 kg.
- date: 2025-06-27
  time: '13:30'
  text: 10 kg on the pin. Open-hand hangs allowed, feet on. Did not ask for a date.
- date: 2025-08-08
  time: '15:00'
  text: 14 kg. Crimps on big holds from Monday.
- date: 2025-08-16
  time: '12:50'
  text: Crimped a jug and nothing hurt.
- date: 2025-09-12
  time: '14:20'
  text: Discharged, six months less three days after the pop. Ilse tested it against her own hand, shrugged, and told me to keep taping for anything small until Christmas.
- date: 2025-09-12
  time: '20:00'
  text: 'Everything about the plan is in the [[🦾 Finger pulley return protocol]]. What I changed besides doing my homework: volume days stay volume days (the yellow crimp was a 6A+ on a day meant for 5s, and I was showing off to nobody); I warm the fingers up now, five minutes, before the first problem and not during it; deadlifts went into straps from April until today, and [[Bram Keller|Bram]] rewrote a whole block so that nothing hung from the left hand; and feet, because four months of slabs did more for my climbing than the two years before them. I added [[🧭 Rest]] to my values on 30 March and still break it more than any of the others. Ilse, on the first visit: tendons and pulleys do not heal from being left alone, they heal from being loaded a little less than they would like. It was an irritation, not a tragedy. It cost one season of crimping, nine physiotherapy visits and eleven rolls of tape.'
- date: 2025-12-06
  time: '13:40'
  text: 'Postscript: 6B. The finger did not mention itself.'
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
created: 2025-03-15
updated: 2025-12-06
demo: true
cover: "[[2025-03-15 - Left ring finger A2 pulley strain Cover.png]]"
aliases:
  - "pulley"
  - "ring finger"
  - "the finger"
---

```sylvics-view
EntityDashboardHero
```
