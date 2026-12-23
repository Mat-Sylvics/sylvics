---
syl-icon: 🩹
sylvics-up: "[[🩹 0. Injuries Masterpage]]"
sylvics-fullscreen: true
cssclasses:
  - dashboard
Type: Injury
Date: 2025-08-28
Name: Blistered heels in Triglav
Status: Resolved
Resolved_Date: 2025-09-02
Severity: 2
Rehab: "[[🦾 Skin care for split tips]]"
Incident_Log:
  - date: 2025-08-27
    time: "16:30"
    text: "The long walk from [[🏞️ Lake Bohinj|Bohinj]] into [[🏞️ Triglav National Park]], in boots I bought for [[✈️ Slovenia in late August]] and had worn twice, round the flat. The mistake everybody is told not to make. Hot spots by the second hour, then rain, then wet socks, and we turned back at the saddle for the weather before I had to admit to the heels."
  - date: 2025-08-28
    time: "08:10"
    text: "Both heels: one blister each, the left one the size of a two-euro coin and already open. Cleaned, covered. Swam instead of walking, which was no hardship."
  - date: 2025-08-29
    time: "10:00"
    text: "Second day in sandals. The short walk [[Noor Haddad|Noor]] wanted became a shorter one and a long lunch."
  - date: 2025-08-30
    time: "09:00"
    text: "Bus back to [[🏙️ Ljubljana]] in trainers with the heels padded. Fine."
  - date: 2025-09-02
    time: "07:00"
    text: "Skin closed. The boots are on the balcony being worn in by the weather. Looked after them the way I look after fingertips in winter ([[🦾 Skin care for split tips]]): clean, leave the edges alone, balm at night. The bill, in full: one walk shortened and two days in sandals."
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
created: 2025-08-28
updated: 2025-09-02
demo: true
cover: "[[2025-08-28 - Blistered heels in Triglav Cover.png]]"
aliases:
  - "heels"
  - "blister"
  - "blisters"
---

```sylvics-view
EntityDashboardHero
```
