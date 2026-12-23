---
sylvics-up: "[[🦾 0. Recovery Protocols Masterpage]]"
syl-icon: 🦾
cssclasses:
  - dashboard
  - sylvics-fullscreen
  - recovery-protocol
Type: Protocol
Status: Completed
Quote: Six weeks from a rolled right ankle back to jumping down off the wall.
Phase_Guidelines: |-
  From the leaflet urgent care gave me in October 2022, for [[🩹 2022-10-08 - Right ankle sprain]]. Copied here from a photo of the leaflet, which I had kept for two years in a folder called *misc*.

  1. **Days 1 to 3:** rest it, raise it, compress it. Crutches if needed.
  2. **Days 4 to 14:** walk on it as normally as possible. Draw the alphabet with the foot.
  3. **Weeks 3 to 4:** balance on one leg; calf raises on a step.
  4. **Weeks 5 to 6:** hop, then jump down from a low height, then climb.
Daily_Routine:
  - text: Ankle alphabet, twice through
    completed: true
  - text: Single-leg balance, 3 x 30 seconds, by the kitchen counter
    completed: true
  - text: Calf raises on the bottom stair, 2 x 15
    completed: true
Weekly_Routine:
  - text: "One longer walk on uneven ground: the park, not the pavement"
    completed: true
  - text: "From week 5: jump down from the first hold, both feet, ten times"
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
  - date: 2022-11-19
    hours: 1.0
    text: Back at the wall properly. Jumped off on purpose.
  - date: 2022-11-05
    hours: 0.75
    text: Vertical problems only, down-climbed everything.
  - date: 2022-10-24
    hours: 0.25
    text: Thirty seconds on one leg with my eyes shut. Wobbly.
  - date: 2022-10-10
    hours: 0.25
    text: Alphabet. The letter K is the hard one.
Practice_Hours: 2.25
Notes: |-
  Historic. Six weeks, exactly as the leaflet said, which I found almost insulting.

  The single-leg balance stayed: it is still in [[🏋️ Ten-minute mobility]] on days when I remember, done while the kettle boils.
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
updated: 2025-01-11
demo: true
cover: "[[2022-10-08 - Right ankle sprain Cover.png]]"
Subtitle_Key: Quote
---

```sylvics-view
EntityDashboardHero
```
