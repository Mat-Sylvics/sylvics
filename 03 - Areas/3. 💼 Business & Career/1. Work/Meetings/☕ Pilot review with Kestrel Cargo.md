---
tags:
  - meeting
Date: 2025-01-29
Time: "10:00"
Duration: "00:50"
Type: Review
Status: Completed
Linked_Client:
  - "[[Rafael Quint]]"
  - "[[🤝 Kestrel Cargo - Exceptions Inbox pilot]]"
Linked_Project:
  - "[[📂 Exceptions Inbox pilot with Kestrel Cargo]]"
Previous_Meeting:
  - "[[☕ One-to-one with Dov - launch risks]]"
Next_Meeting:
  - "[[☕ Launch go or no-go]]"
sylvics-up: "[[2. Meetings & Calls]]"
sylvics-fullscreen: true
meeting_agenda: |-
  - The list-length numbers Rafael pulled
  - What his dispatchers do with the list by ten o'clock
  - What the pilot still has to prove before 14 February
meeting_notes: |-
  Video, four squares. Rafael, Marijke Voss from their IT side, Dov listening with his camera off, me.

  - I showed the average first. Rafael said *show me Tuesday*. Tuesday: **214 open exceptions per dispatcher before nine.**
  - Nobody reads 214 of anything. His people scroll to the customers they already worry about and close the tab.
  - Marijke's concern is different: the integration is stable and she would like it to stay boring. Fair.
  - The pilot at [[🏢 Kestrel Cargo]] has proved the inbox *works*. It has not proved it is *useful*. Those are two findings and only one of them is good.

  The number changed the room faster than a month of me saying the list felt long. Filed under [[🧠 Numbers are an argument, not an answer]]: the 214 did not tell us what to build, it ended the argument about whether there was a problem.

  The number Rafael brought, for the record: **214 open exceptions per dispatcher** on an ordinary day.
meeting_action_items:
  - text: Send Rafael the Tuesday breakdown by exception type
    completed: true
  - text: Book the morning on the dispatch floor for the Rotterdam visit
    completed: true
  - text: Sketch what *five things that need a human* would look like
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
syl-icon: 📊
created: 2025-01-29
updated: 2025-01-29
demo: true
---

​	
```sylvics-view
EntityDashboardHero
```
