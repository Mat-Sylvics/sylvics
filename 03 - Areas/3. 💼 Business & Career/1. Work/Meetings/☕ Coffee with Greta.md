---
tags:
  - meeting
Date: 2025-11-20
Time: "10:15"
Duration: "00:40"
Type: One-to-one
Status: Completed
Linked_Client:
  - "[[Greta Holm]]"
Linked_Project:
  - "[[📂 Promotion case for Group Product Manager]]"
  - "[[📂 Carrier Scorecards discovery]]"
Previous_Meeting: []
Next_Meeting: []
sylvics-up: "[[2. Meetings & Calls]]"
sylvics-fullscreen: true
meeting_agenda: |-
  - Say congratulations properly
  - How we work now that she is the group lead
  - Scorecards: what she needs to know
meeting_notes: |-
  Quay House canteen, the table by the window nobody likes because of the draught. **Better than expected**, which says more about what I expected.

  - I congratulated her and meant about eighty percent of it. She noticed and did not make me pretend to the rest.
  - She said she had assumed I would get it. I said I had assumed that too. We both laughed, a bit late.
  - She is polished in rooms where I am plain. Watching her this week I can see that is not decoration; it is how the people upstairs find out what a team did.
  - On [[📂 Carrier Scorecards discovery]]: she wants the readout in front of the executive group in January and wants **me** to give it. That is one of my two gaps, handed to me with a date.
  - She asked what I need from her. I said: disagreement in private, early. She said the same back.

  **How it went:** better than expected.
meeting_action_items:
  - text: Send Greta the scorecards one-pager before Monday
    completed: true
  - text: Put the January readout into the 2026 plan as the first item
    completed: true
Dashboard_Prefix: MEETING
Dashboard_Prefix_Color: "#93c5fd"
Header_Schema:
  - color: '#e5e7eb'
    icon: 📅
    label: When
    key: ''
    type: formula
    options: []
    formula: 'const s = String(p.Date && p.Date.toISODate ? p.Date.toISODate() : (p.Date || '''')).slice(0, 10); const m = window.moment; const ok = /^\d{4}-\d{2}-\d{2}$/.test(s) && m; return ok ? m(s, ''YYYY-MM-DD'').format(''D MMMM YYYY'') : ''--'';'
    subFormula: 'const s = String(p.Date && p.Date.toISODate ? p.Date.toISODate() : (p.Date || '''')).slice(0, 10); const m = window.moment; const ok = /^\d{4}-\d{2}-\d{2}$/.test(s) && m; if (!ok) return ''''; const t = String(p.Time || '''').trim(); return m(s, ''YYYY-MM-DD'').format(''dddd'') + (t ? '' · '' + t : '''');'
  - color: '#e5e7eb'
    icon: ⏱️
    label: Length
    key: ''
    type: formula
    options: []
    formula: 'const d = String(p.Duration || '''').trim(); if (!d) return ''--''; const mm = d.match(/^(\d+):(\d{2})$/); let n = mm ? (+mm[1]) * 60 + (+mm[2]) : parseInt(d); if (!n) return d; const h = Math.floor(n / 60), r = n % 60; return (h ? h + '' h'' : '''') + (h && r ? '' '' : '''') + (r ? r + '' min'' : '''');'
  - color: '#e5e7eb'
    icon: 🏷️
    label: Kind
    key: Type
    type: select
    options:
      - One-to-one
      - Sync
      - Review
      - Retro
      - Workshop
      - Kickoff
      - Planning
    formula: ''
  - color: '#e5e7eb'
    icon: 👤
    label: With
    key: ''
    type: formula
    options: []
    formula: 'const L = [].concat(p.Linked_Client || []).map((x) => String(x && x.path ? x.path : x || '''').replace(/^!?\[\[|\]\]$/g, '''').split(''|'')[0]).filter(Boolean); const F = L.map((n) => app.metadataCache.getFirstLinkpathDest(n, '''')).filter(Boolean); const P = F.filter((f) => /Contacts/.test(f.path)); if (!P.length) return ''--''; return { html: P.map((f) => f.basename.replace(/^[^\p{L}\p{N}]+/u, '''')).join('', ''), link: P[0].path };'
    hideEmpty: true
  - color: '#e5e7eb'
    icon: 🤝
    label: For
    key: ''
    type: formula
    options: []
    formula: 'const L = [].concat(p.Linked_Client || []).map((x) => String(x && x.path ? x.path : x || '''').replace(/^!?\[\[|\]\]$/g, '''').split(''|'')[0]).filter(Boolean); const F = L.map((n) => app.metadataCache.getFirstLinkpathDest(n, '''')).filter(Boolean); const C = F.filter((f) => !/Contacts/.test(f.path)); if (!C.length) return ''--''; return { html: C.map((f) => f.basename.replace(/^[^\p{L}\p{N}]+/u, '''')).join('', ''), link: C[0].path };'
    hideEmpty: true
  - color: '#3b82f6'
    icon: 🚦
    label: Status
    key: ''
    type: formula
    options: []
    formula: 'const s = String(p.Status || '''').trim(); if (!s || /complete/i.test(s)) return ''--''; return { html: s, color: /cancel/i.test(s) ? ''#f87171'' : ''#fbbf24'' };'
    hideEmpty: true
Dashboard_Layout:
  - color: '#3b82f6'
    icon: 🧭
    label: AGENDA
    key: meeting_agenda
    type: textarea
    folder: ''
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
    autoHeight: true
    plainFrame: true
  - color: '#3b82f6'
    icon: ☑️
    label: NEXT STEPS
    key: meeting_action_items
    type: action_items
    folder: ''
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
    foldDone: true
    itemName: STEP
    itemNames: steps
  - color: '#3b82f6'
    icon: 📝
    label: NOTES
    key: meeting_notes
    type: textarea
    folder: ''
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    autoHeight: true
    plainFrame: true
  - color: '#3b82f6'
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
  - color: '#3b82f6'
    icon: 👤
    label: WITH AND FOR
    key: Linked_Client
    type: link_list
    folder: ''
    options: []
    options2: []
    width: 50%
    hideZero: true
    allowCreate: true
  - color: '#3b82f6'
    icon: 📂
    label: PROJECT
    key: Linked_Project
    type: link_list
    folder: 02 - Planning/3. 🚀 Execution/1. 📂 Projects
    options: []
    options2: []
    width: 50%
    hideZero: true
    allowCreate: true
  - color: '#3b82f6'
    icon: ⏮️
    label: BEFORE
    key: Previous_Meeting
    type: link_list
    folder: ''
    options: []
    options2: []
    width: 50%
    hideZero: true
    allowCreate: true
    hideEmpty: true
  - color: '#3b82f6'
    icon: ⏭️
    label: AFTER
    key: Next_Meeting
    type: link_list
    folder: ''
    options: []
    options2: []
    width: 50%
    hideZero: true
    allowCreate: true
    hideEmpty: true
  - color: '#3b82f6'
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
    slimEmpty: true
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Inherit_Blueprint: ""
cssclasses:
  - dashboard
Dashboard_Header_Color: "#4A9EFF"
syl-icon: ☕
created: 2025-11-20
updated: 2025-11-20
demo: true
---

​	
```sylvics-view
EntityDashboardHero
```
