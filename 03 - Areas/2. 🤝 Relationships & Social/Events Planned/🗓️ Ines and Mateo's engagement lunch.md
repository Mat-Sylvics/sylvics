---
Event_Summary: |-
  A week after [[Mateo Varga]] asked [[Ines Castellan]] at the lake, lunch at their flat in [[🏙️ Brannock]]. Seven hours door to door for a four-hour lunch, and worth it.

  [[Agnes Castellan]] came down from Averley the day before. [[Jonas Reuter]] and I took the early train. Mateo cooked, Ines showed the ring once and then put her hand in her pocket.

  Mum cried at the pudding. Nobody set a date.
Moodboard:
  - 99 - Meta/4. Attachments/2. My Files/03 - Areas/2. 🤝 Relationships & Social/Events Planned/Ines and Mateo's engagement lunch - Photo 2.jpg
  - 99 - Meta/4. Attachments/2. My Files/03 - Areas/2. 🤝 Relationships & Social/Events Planned/Ines and Mateo's engagement lunch - Photo 3.jpg
Action_Items:
  - text: Book the trains, out early and back the same evening
    completed: true
  - text: Bring the bottle Emil chose
    completed: true
  - text: Ask Ines, not Mum, what help she actually wants
    completed: false
Run_Of_Show:
  - time: "07:00"
    event: Out of the flat for the early train
  - time: "10:45"
    event: Their flat in Brannock. The ring, shown once
  - time: "11:30"
    event: Lunch, Mateo cooking
  - time: "14:30"
    event: Pudding. Mum cries
  - time: "15:30"
    event: Train back
  - time: "19:00"
    event: Home
Target_Budget: 70
Budget:
  - item: Train to Brannock and back
    cost: 64
  - item: Bottle from Emil's cellar, his gift
    cost: 0
tags:
  - event
Type:
  - Gathering
Date: 2025-08-17
Place: "[[🏡 Ines and Mateo's flat]]"
Location: Ines and Mateo's flat, Brannock
Status: ✅ Completed
Category:
  - Family
Energy_Delta: 25
Pending_Guests: []
Confirmed_Guests:
  - "[[Ines Castellan]]"
  - "[[Mateo Varga]]"
  - "[[Agnes Castellan]]"
  - "[[Jonas Reuter]]"
Declined_Guests: []
cssclasses:
  - entity-theme
  - dashboard
  - sylvics-dashboard
  - transparent-bg
sylvics-fullscreen: true
sylvics-up: "[[2. Event Planner]]"
Dashboard_Layout:
  - color: '#FF6B8A'
    icon: 🎯
    label: SUMMARY
    key: Event_Summary
    type: textarea
    folder: ''
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    autoHeight: true
    plainFrame: true
  - color: "#FF6B8A"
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
    hideEmpty: true
  - color: '#FF6B8A'
    icon: ☑️
    label: NEXT STEPS
    key: Action_Items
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
  - color: '#FF6B8A'
    icon: 🕒
    label: SCHEDULE
    key: Run_Of_Show
    type: agenda
    folder: ''
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: '#FF6B8A'
    icon: 👥
    label: GUEST LIST
    key: ''
    type: rsvp_table
    folder: ''
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: '#FF6B8A'
    icon: 💰
    label: BUDGET
    key: Budget
    type: financial_ledger
    folder: ''
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: '#FF6B8A'
    icon: 🔗
    label: LINKED FROM
    key: ''
    type: linked_from
    folder: ''
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
    slimEmpty: true
  - color: '#FF6B8A'
    icon: 🖼️
    label: MOODBOARD
    key: Moodboard
    type: gallery
    folder: ''
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
Dashboard_Prefix: PLANNED EVENT
Dashboard_Header_Color: "#FF6B8A"
Header_Schema:
  - color: '#FF6B8A'
    icon: 🚦
    label: Status
    key: Status
    type: select
    options:
      - 💡 Idea
      - 📅 Planned
      - 📨 Invites Sent
      - 🎟️ Booked
      - ✅ Completed
      - ❌ Cancelled
    formula: ''
    colors:
      💡 Idea: '#c4b5fd'
      📅 Planned: '#fbbf24'
      📨 Invites Sent: '#fbbf24'
      🎟️ Booked: '#60a5fa'
      ✅ Completed: '#34d399'
      ❌ Cancelled: '#f87171'
  - color: "#e5e7eb"
    icon: 📅
    label: When
    key: ""
    type: formula
    formula: "const s = String(p.Date && p.Date.toISODate ? p.Date.toISODate() : (p.Date || '')).slice(0, 10); const m = window.moment; const ok = /^\\d{4}-\\d{2}-\\d{2}$/.test(s) && m; return ok ? m(s, 'YYYY-MM-DD').format('D MMMM YYYY') : '--';"
    subFormula: "const s = String(p.Date && p.Date.toISODate ? p.Date.toISODate() : (p.Date || '')).slice(0, 10); const m = window.moment; const ok = /^\\d{4}-\\d{2}-\\d{2}$/.test(s) && m; if (!ok) return ''; const t = clock && clock.moment ? clock.moment().format('YYYY-MM-DD') : m().format('YYYY-MM-DD'); const n = m(s, 'YYYY-MM-DD').diff(m(t, 'YYYY-MM-DD'), 'days'); if (n > 1) return 'in ' + n + ' days'; if (n === 1) return 'tomorrow'; if (n === 0) return 'today'; if (n === -1) return 'yesterday'; return m(s, 'YYYY-MM-DD').format('dddd');"
  - color: '#e5e7eb'
    icon: 📍
    label: Where
    key: ''
    type: formula
    formula: 'const raw = String(p.Place && p.Place.path ? p.Place.path : (p.Place || '''')).replace(/^!?\[\[|\]\]$/g, '''').split(''|'')[0]; const f = raw ? app.metadataCache.getFirstLinkpathDest(raw, '''') : null; const name = f ? f.basename.replace(/^[^\p{L}\p{N}]+/u, '''').trim() : ''''; const loc = String(p.Location || '''').trim(); if (f) return { html: name, link: f.path }; return loc ? loc.split('','')[0] : ''--'';'
    subFormula: 'const raw = String(p.Place && p.Place.path ? p.Place.path : (p.Place || '''')).replace(/^!?\[\[|\]\]$/g, '''').split(''|'')[0]; const f = raw ? app.metadataCache.getFirstLinkpathDest(raw, '''') : null; const name = f ? f.basename.replace(/^[^\p{L}\p{N}]+/u, '''').trim() : ''''; const loc = String(p.Location || '''').trim(); if (!loc) return ''''; if (!f) return loc.split('','').slice(1).join('','').trim(); const esc = name.replace(/[.*+?^${}()|[\]\\]/g, ''\\$&''); const rest = loc.replace(new RegExp(''^'' + esc + '',?\\s*'', ''i''), ''''); return rest.toLowerCase() === name.toLowerCase() ? '''' : rest;'
  - color: '#e5e7eb'
    icon: 🏷️
    label: Kind
    key: ''
    type: formula
    formula: const a = [].concat(p.Category || []).filter(Boolean).map(String); const b = [].concat(p.Type || []).filter(Boolean).map(String); const s = [a.join(', '), b.join(', ')].filter(Boolean).join(' · '); return s || '--';
  - color: '#e5e7eb'
    icon: 👥
    label: Guests
    key: RSVP
    type: rsvp
    formula: ''
  - color: '#e5e7eb'
    icon: 🔋
    label: Energy
    key: ''
    type: formula
    formula: 'if (!/complete/i.test(String(p.Status || ''''))) return ''--''; const v = parseFloat(p.Energy_Delta); if (isNaN(v)) return ''--''; const col = v < 0 ? ''#f87171'' : v > 0 ? ''#34d399'' : ''#e5e7eb''; return { html: (v > 0 ? ''+'' : v < 0 ? ''−'' : '''') + Math.abs(v), color: col };'
    subFormula: 'const v = parseFloat(p.Energy_Delta); if (isNaN(v)) return ''''; return v <= -25 ? ''drained'' : v < 0 ? ''tiring'' : v === 0 ? ''no change'' : v < 25 ? ''good'' : ''lifted'';'
    hideEmpty: true
Strip_Emojis: true
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Inherit_Blueprint: ""
Dashboard_Prefix_Color: "#fda4af"
RSVP: ""
Cover_Alignment: Right
Dashboard_Background: ""
syl-icon: 💍
created: 2025-08-17
updated: 2025-08-18
demo: true
---

<div class="syl-aurora"></div>

```sylvics-view
EntityDashboardHero
```
