---
tags:
  - meeting
Date: 2025-04-30
Time: "10:00"
Duration: "00:55"
Type: Sync
Status: Completed
Linked_Client:
  - "[[Lucía Ortega]]"
  - "[[Priya Raman]]"
  - "[[Tomasz Wilk]]"
Linked_Project:
  - "[[📂 Merge the Exceptions and Tracking roadmaps]]"
Previous_Meeting:
  - "[[☕ Launch retrospective]]"
Next_Meeting:
  - "[[☕ Q3 planning - merged team]]"
sylvics-up: "[[2. Meetings & Calls]]"
sylvics-fullscreen: true
meeting_agenda: |-
  - What was said at [[🎫 All-hands - the reorganisation]], in plain words
  - Questions
  - What does not change this week
meeting_notes: |-
  I had about a third of the answers. I said so at the start and then wrote every question on the board so that nobody had to ask twice.

  - Priya is going to Platform. She knew before the room did and still let me say it.
  - Lucía will manage the merged team. Calm about it; she has already redrawn the on-call rota in her head.
  - Tomasz asked whether there will be one designer for two products. I do not know.
  - What does not change this week: the triage test, the Nordlys backlog, stand-up at 09:15.

  The list of questions is below. It is longer than the list of answers and I would rather they saw that than a slide.

  **Questions I could not answer**

  - Who decides the order when Exceptions and Tracking both want the same engineer?
  - Is there one roadmap or two?
  - Who is my manager after Dov? *(I did not know yet that this was a question.)*
  - Does on-call double?
  - What happens to the things we promised Nordlys?
  - Is anyone losing their job? **Asked by nobody, heard by everyone.**
meeting_action_items:
  - text: Take the open questions to Dov in writing, today
    completed: true
  - text: "Lucía: book something for the two teams that is not a meeting. She suggests [[🎳 The Lock-Up]]"
    completed: true
  - text: Answer every question on the board, or say who will, by 12 May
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
syl-icon: 🧩
created: 2025-04-30
updated: 2025-05-12
demo: true
---

​	
```sylvics-view
EntityDashboardHero
```
