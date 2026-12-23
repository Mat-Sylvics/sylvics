---
Event_Summary: 'The first visit to [[Noor Haddad]] in [[🏙️ Copenhagen]]: a long weekend, **Friday 20 to Monday 23 February 2026**, pencilled. Trains are not booked. I am waiting for Noor to confirm she is not at a book fair. Jonas stays home with Pallet: this one is mine.


  I have never been to [[🌍 Denmark]]. February will be cold, dark by five and windy off the harbour, and I do not mind, because the point is her kitchen table and not the weather.


  **What I want from four days**

  - Read a draft *in the same room* for once and watch her face at the cut.

  - See where she works and walk her route to it.

  - One museum, one swim if the harbour baths are open and I am brave, one long dinner with Kwame Mensah''s records on.


  The trip record will be [[✈️ Copenhagen to see Noor]]. She has offered [[🛏️ Noor''s spare room in Copenhagen]], which she describes as a cupboard with ambitions.'
Moodboard:
  - 99 - Meta/4. Attachments/2. My Files/03 - Areas/2. 🤝 Relationships & Social/Events Planned/Visit Noor in Copenhagen - Photo 1.jpg
  - 99 - Meta/4. Attachments/2. My Files/03 - Areas/2. 🤝 Relationships & Social/Events Planned/Visit Noor in Copenhagen - Photo 2.jpg
  - 99 - Meta/4. Attachments/2. My Files/03 - Areas/2. 🤝 Relationships & Social/Events Planned/Visit Noor in Copenhagen - Photo 3.jpg
Action_Items:
- text: Agree the weekend with Noor on the Sunday call
  completed: true
- text: Book the trains once she confirms, before the price moves again
  completed: false
- text: Ask Edith about Pallet's weekend breakfasts
  completed: false
- text: Request Friday and Monday as leave
  completed: false
- text: 'Bring the things she says she cannot buy there: the tea, the pickles'
  completed: false
Run_Of_Show:
- time: 07:00
  event: 'Friday 20th: the early train, not yet booked, one change and a whole day with a book'
- time: '21:00'
  event: 'Friday: a late supper at her kitchen table'
- time: '11:00'
  event: 'Saturday: her route to work on foot, then the one museum'
- time: '19:30'
  event: 'Saturday: the long dinner, Kwame Mensah''s records on'
- time: 09:00
  event: 'Sunday: the harbour baths, if they are open and I am brave'
- time: '15:00'
  event: 'Sunday: her kitchen table and a draft, in the same room for once'
- time: 07:00
  event: 'Monday 23rd: the train home, the whole day'
Target_Budget: 400
Budget:
- item: Trains both ways, priced twice, not booked
  cost: 170
- item: Staying in Noor's spare room
  cost: 0
- item: Food, coffee, one good dinner out
  cost: 150
- item: Getting around the city
  cost: 30
- item: Something for the flat
  cost: 20
tags:
  - event
Type:
  - Trip
Date: 2026-02-20
Place: "[[🛏️ Noor's spare room in Copenhagen]]"
Location: Copenhagen, Noor's flat
Status: 📅 Planned
Category:
  - Social
  - Personal
  - Recreational
Energy_Delta: 0
Pending_Guests: []
Confirmed_Guests:
  - "[[Noor Haddad]]"
Declined_Guests:
- '[[Jonas Reuter]]'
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
syl-icon: 🧣
created: 2025-10-19
updated: 2025-12-21
demo: true
---

<div class="syl-aurora"></div>

```sylvics-view
EntityDashboardHero
```
