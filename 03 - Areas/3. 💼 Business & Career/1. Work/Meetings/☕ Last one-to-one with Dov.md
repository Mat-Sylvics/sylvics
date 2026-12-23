---
tags:
  - meeting
Date: 2025-06-25
Time: "14:00"
Duration: "01:00"
Type: One-to-one
Status: Completed
Linked_Client:
  - "[[Dov Almasi]]"
Linked_Project:
  - "[[📂 Merge the Exceptions and Tracking roadmaps]]"
Previous_Meeting:
  - "[[☕ Q3 planning - merged team]]"
Next_Meeting:
  - "[[☕ First one-to-one with Katarina]]"
sylvics-up: "[[2. Meetings & Calls]]"
sylvics-fullscreen: true
meeting_agenda: |-
  - Handover: what Katarina should hear from me and not from a document
  - His question for me
  - Mine for him: what would he do in my place?
meeting_notes: |-
  The usual room, the usual Wednesday, for the last time after five years of them. Record of what he taught me is in [[🎓 Mentorship with Dov Almasi]].

  **What he would do in my place:**

  - Write Katarina four pages before she asks. *She reads documents properly; use that.*
  - Do not wait to be noticed. He said he should have put me forward a year ago and did not want a fight with Sales about headcount. I believe him and it still stung.
  - Keep the merged roadmap as one list even when it would be easier not to.
  - Talk to Leona. He said it twice. He has never met her; he knows her from what I quote. See [[🎓 Mentorship with Leona Abara]].

  He asked what I will miss. I said: being asked what I would do if it were my company. He said that was never a management technique, he just wanted to know.

  *One to keep. I will want to read this again.*
meeting_action_items:
  - text: "[[📌 Write the context document for Katarina]]"
    completed: true
  - text: Message Leona about lunch in July
    completed: true
  - text: Say something at the farewell tomorrow that is true and short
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
syl-icon: 👋
created: 2025-06-25
updated: 2025-06-27
demo: true
---

​	
```sylvics-view
EntityDashboardHero
```
