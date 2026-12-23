---
sylvics-up: "[[🦾 0. Recovery Protocols Masterpage]]"
syl-icon: 🦾
cssclasses:
  - dashboard
  - sylvics-fullscreen
  - recovery-protocol
Type: Protocol
Status: Completed
Quote: A spring of no running, flat cycling and step-downs for a sore left knee.
Phase_Guidelines: |-
  What I did in spring 2021 for [[🩹 2021-04-17 - Left knee pain from running]]. Nobody prescribed it. I read three sensible pages and one alarming forum, and kept the parts the sensible pages agreed on.

  - **No running.** Not a little. None.
  - **Cycling on the flat**, easy gear, saddle a centimetre higher than I thought
  - **Step-downs off the bottom stair**, slowly, knee tracking over the second toe
  - Stairs normally as soon as they stop being sharp
Daily_Routine:
  - text: Step-downs, 2 x 10 on the left leg
    completed: true
  - text: Side-lying leg raises, 2 x 15
    completed: true
  - text: Take the stairs at normal speed and note how it feels
    completed: true
Weekly_Routine:
  - text: Three flat rides of 15 to 20 km
    completed: true
  - text: One test jog round the block (week 5)
    completed: false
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
  - date: 2021-05-22
    hours: 1.25
    text: Thirty flat kilometres. Stairs silent. Done.
  - date: 2021-05-08
    hours: 1.0
    text: First ride, twenty kilometres along the north bank.
  - date: 2021-04-26
    hours: 0.25
    text: Step-downs. The left knee wanders inwards; the right does not.
  - date: 2021-04-20
    hours: 0.25
    text: Started. No running from today.
Practice_Hours: 2.75
Notes: |-
  Historic, with an unusual ending: the protocol finished and the activity it was returning me to did not come back. I never went back to running.

  What came back was [[🪁 Cycling]], and that has lasted four years longer than the running did.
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
created: 2025-01-19
updated: 2025-01-19
demo: true
cover: "[[2021-04-17 - Left knee pain from running Cover.png]]"
Subtitle_Key: Quote
---

```sylvics-view
EntityDashboardHero
```
