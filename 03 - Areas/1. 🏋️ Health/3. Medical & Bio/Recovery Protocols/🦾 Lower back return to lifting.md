---
sylvics-up: "[[🦾 0. Recovery Protocols Masterpage]]"
syl-icon: 🦾
cssclasses:
  - dashboard
  - sylvics-fullscreen
  - recovery-protocol
Type: Protocol
Status: Maintenance
Quote: Four weeks from a tweaked lower back to a deadlift off the floor, broomstick first.
Phase_Guidelines: |-
  What [[Bram Keller]] had me do in June 2023 after [[🩹 2023-05-19 - Lower back tweak]], before he would put weight on a bar.

  - **Week 1:** walk every day. No lifting. No stretching it to see if it still hurts.
  - **Week 2:** the hinge with a broomstick held along the spine: head, upper back and tailbone all touching it, all the way down.
  - **Week 3:** [[🏋️ Romanian deadlift]] with the empty bar, 3 x 8, filmed from the side.
  - **Week 4:** deadlift from blocks at 40, then from the floor.

  *If the stick leaves your back, the rep does not count.*
Daily_Routine:
  - text: Twenty-minute walk, every day of the first fortnight
    completed: true
  - text: Broomstick hinge, 2 x 10, three points of contact
    completed: true
  - text: Dead bug, 2 x 8 a side
    completed: true
Weekly_Routine:
  - text: Romanian deadlift, empty bar, 3 x 8, filmed
    completed: true
  - text: Deadlift from blocks, 40 kg, 3 x 5 (week 4)
    completed: true
  - text: Send Bram the side-on video before adding weight
    completed: true
Dashboard_Layout:
  - color: '#ef4444'
    icon: 🧭
    label: PHASE GUIDELINES
    key: Phase_Guidelines
    type: textarea
    folder: ''
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    autoHeight: true
    plainFrame: true
  - color: '#ef4444'
    icon: 🌅
    label: DAILY ROUTINE
    key: Daily_Routine
    type: action_items
    folder: ''
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
    keepText: true
  - color: '#ef4444'
    icon: 🏋️
    label: WEEKLY ROUTINE
    key: Weekly_Routine
    type: action_items
    folder: ''
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
    keepText: true
  - color: '#ef4444'
    icon: 🗒️
    label: SESSIONS
    key: Log
    type: practice_log
    folder: ''
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    order: asc
    addLabel: + LOG SESSION
    inline: true
  - color: '#ef4444'
    icon: 📝
    label: NOTES
    key: Notes
    type: textarea
    folder: ''
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    autoHeight: true
    plainFrame: true
  - color: '#ef4444'
    icon: 🔁
    label: KEPT
    key: Kept
    type: textarea
    folder: ''
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    autoHeight: true
    plainFrame: true
    placeholder: What you still do now that it is over, one line each.
  - color: '#ef4444'
    icon: 📓
    label: IN THE JOURNAL
    key: ''
    type: journal_mentions
    folder: ''
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    byName: true
    hideEmpty: true
  - color: '#ef4444'
    icon: 🔗
    label: LINKED FROM
    key: ''
    type: linked_from
    folder: ''
    options:
      - notvia=Rehab
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    slimEmpty: true
Dashboard_Prefix: RECOVERY PROTOCOL
Dashboard_Header_Color: "#ef4444"
Log:
  - date: 2023-06-12
    hours: 1.0
    text: Deadlift from the floor, 40 for fives. Flat back.
  - date: 2023-06-07
    hours: 0.75
    text: Romanian deadlifts with the bar. Hamstrings found.
  - date: 2023-06-02
    hours: 1.0
    text: First session with Bram. Twenty minutes of empty bar, then the broomstick.
  - date: 2023-05-24
    hours: 0.5
    text: Walked the long way round the park. Looser afterwards.
Practice_Hours: 3.25
Notes: |-
  Historic, except that it never really ended. The broomstick drill and the light Romanian deadlifts are still my warm-up on every deadlift day, eighteen months on. They are the reason my set-up takes so long and the reason it holds.

  In February Bram sent a short video of the same drill, because my hips had started rising first again under 100.

  **Where the drills live now**

  - The drill itself: [[📱 Strength basics|The hip hinge with a broomstick]]
  - The lift it protects: [[🏋️ Deadlift]], and the wider skill, [[♦️ Barbell technique]]
  - Everything Bram has said about a hinge that worked: [[Bram's cues, collected]]
Strip_Emojis: true
tags:
  - health
  - protocol
Dashboard_Prefix_Color: "#fca5a5"
Header_Schema:
  - color: '#ef4444'
    icon: 🚦
    label: Status
    key: Status
    type: select
    options:
      - Active
      - Maintenance
      - Completed
    formula: ''
    folder: ''
    hideZero: false
    colors:
      Active: '#fbbf24'
      Maintenance: '#60a5fa'
      Completed: '#34d399'
  - color: '#e5e7eb'
    icon: 🩹
    label: For
    key: ''
    type: formula
    options: []
    formula: 'const me = p.file && p.file.name; if (!me) return ''--''; const hits = app.vault.getMarkdownFiles().filter(f => { const fm = (app.metadataCache.getFileCache(f) || {}).frontmatter; if (!fm || !fm.Rehab) return false; const r = String(fm.Rehab); return r.includes(''[['' + me + '']]'') || r.includes(''[['' + me + ''|''); }).sort((a, b) => a.basename.localeCompare(b.basename)); if (!hits.length) return ''--''; const nm = f => { const fm = (app.metadataCache.getFileCache(f) || {}).frontmatter || {}; return String(fm.Name || f.basename.replace(/^[^\p{L}\p{N}]+/u, '''').replace(/^\d{4}-\d{2}-\d{2}\s*-\s*/, '''')); }; return { html: hits.map(nm).join('' · ''), link: hits[0].path };'
    folder: ''
    hideZero: false
    hideEmpty: true
  - color: '#e5e7eb'
    icon: 🗒️
    label: Sessions
    key: ''
    type: formula
    options: []
    formula: 'const L = Array.isArray(p.Log) ? p.Log : []; if (!L.length) return ''--''; return L.length + (L.length === 1 ? '' session'' : '' sessions'');'
    folder: ''
    hideZero: false
    subFormula: 'const L = Array.isArray(p.Log) ? p.Log : []; const h = L.reduce((s, l) => s + (parseFloat(l && l.hours) || 0), 0); if (!h) return ''''; const hh = Math.floor(h), mm = Math.round((h - hh) * 60); return (hh ? hh + '' h'' : '''') + (hh && mm ? '' '' : '''') + (mm ? mm + '' min'' : '''') + '' in all'';'
  - color: '#e5e7eb'
    icon: ⏳
    label: Ran
    key: ''
    type: formula
    options: []
    formula: 'const d = v => { const s = String(v && v.toISODate ? v.toISODate() : (v || '''')).slice(0, 10); return /^\d{4}-\d{2}-\d{2}$/.test(s) ? s : ''''; }; const m = window.moment; const L = (Array.isArray(p.Log) ? p.Log : []).map(l => d(l && l.date)).filter(Boolean).sort(); if (!m || !L.length) return ''--''; const done = /completed/i.test(String(p.Status || '''')); const e = done ? L[L.length - 1] : (window.SylvicsToday ? window.SylvicsToday() : m().format(''YYYY-MM-DD'')); const n = Math.max(0, m(e, ''YYYY-MM-DD'').diff(m(L[0], ''YYYY-MM-DD''), ''days'')); if (n < 14) return n === 1 ? ''1 day'' : n + '' days''; if (n < 63) return Math.round(n / 7) + '' weeks''; const mo = Math.round(n / 30.44); return mo === 1 ? ''1 month'' : mo + '' months'';'
    folder: ''
    hideZero: false
    subFormula: 'const d = v => { const s = String(v && v.toISODate ? v.toISODate() : (v || '''')).slice(0, 10); return /^\d{4}-\d{2}-\d{2}$/.test(s) ? s : ''''; }; const m = window.moment; const L = (Array.isArray(p.Log) ? p.Log : []).map(l => d(l && l.date)).filter(Boolean).sort(); if (!m || !L.length) return ''''; const a = m(L[0], ''YYYY-MM-DD''), b = m(L[L.length - 1], ''YYYY-MM-DD''); const done = /completed/i.test(String(p.Status || '''')); if (!done) return ''since '' + a.format(''D MMM YYYY'') + '' · last '' + b.format(''D MMM YYYY''); if (L.length === 1) return a.format(''D MMM YYYY''); if (a.year() !== b.year()) return a.format(''D MMM YYYY'') + '' – '' + b.format(''D MMM YYYY''); if (a.month() === b.month()) return a.format(''D'') + ''–'' + b.format(''D MMM YYYY''); return a.format(''D MMM'') + '' – '' + b.format(''D MMM YYYY'');'
    whenLabel:
      key: Status
      match: Active|Maintenance
      label: In use for
Centered_Title: true
Immersive_Header: Standard
Minimal_Setup: false
created: 2025-01-11
updated: 2025-02-07
demo: true
cover: "[[2023-05-19 - Lower back tweak Cover.png]]"
Subtitle_Key: Quote
Kept: |-
  - The broomstick hinge on every deadlift day, before the bar: [[📱 Strength basics|The hip hinge with a broomstick]]
  - Light Romanian deadlifts in the same warm-up
  - A side-on video for Bram when the hips start rising first
---

```sylvics-view
EntityDashboardHero
```
