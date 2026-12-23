---
Event_Summary: |-
  [[Jonas Reuter]]'s birthday fell on Monday 22 September, which is no day for a birthday, so on the Monday he got **breakfast and a candle in a boiled egg** and the real thing waited for the weekend.

  The timing worked out better than I planned. I pressed send on the promotion case at 16:10 on Friday, and by Saturday evening there was nothing left for me to improve, so I could sit at [[🍽️ Osteria Lucca]] and actually be there. Five of us: Jonas, me, [[Theo Lindqvist]] with Marisol Pérez, and [[Emil Reuter]], who ate someone else's cooking with the face of a man marking an exam.

  - Jonas had the rabbit and drew the vaulting of the back room on a napkin to settle an argument with Theo.
  - Theo's toast was about the Brannock library and second prize, two weeks old and still warm.
  - The present: **clip-on bike lights**, front and rear, because he has cycled home in the dark without any since 2018.

  Sunday was left empty on purpose. He slept until ten and then rearranged the bookshelf by height.

  Spent in the end: **142 euros**, against a budget of 150.
Moodboard:
  - 99 - Meta/4. Attachments/2. My Files/03 - Areas/2. 🤝 Relationships & Social/Events Planned/Jonas's birthday weekend - Photo 1.jpg
  - 99 - Meta/4. Attachments/2. My Files/03 - Areas/2. 🤝 Relationships & Social/Events Planned/Jonas's birthday weekend - Photo 2.jpg
  - 99 - Meta/4. Attachments/2. My Files/03 - Areas/2. 🤝 Relationships & Social/Events Planned/Jonas's birthday weekend - Photo 3.jpg
Action_Items:
  - text: Book Osteria Lucca for five, the round table at the back
    completed: true
  - text: "Monday the 22nd: breakfast before he leaves, eggs and the good bread"
    completed: true
  - text: Buy the bike lights and charge them before wrapping
    completed: true
  - text: Ask Emil which Saturday he can leave his own kitchen
    completed: true
  - text: Check in November whether the lights are on the bike or in a drawer
    completed: false
Run_Of_Show:
  - time: "09:00"
    event: Lantern Coffee, 300 words, as if nothing were happening
  - time: "11:00"
    event: Chalkline with Caleb while Jonas has the flat to himself
  - time: "19:30"
    event: Osteria Lucca, round table
  - time: "22:30"
    event: Walk home through Fennick, Jonas testing the rear light on every lamp post
Target_Budget: 150
Budget:
  - item: Dinner at Osteria Lucca, my treat
    cost: 124
  - item: Bike lights, front and rear
    cost: 18
  - item: Monday breakfast, from the cupboard
    cost: 0
tags:
  - event
Type:
  - Dinner
  - Gathering
Date: 2025-09-27
Place: "[[🍽️ Osteria Lucca]]"
Location: Osteria Lucca, Fennick
Status: ✅ Completed
Category:
  - Family
  - Social
Energy_Delta: 30
Pending_Guests: []
Confirmed_Guests:
  - "[[Jonas Reuter]]"
  - "[[Theo Lindqvist]]"
  - "[[Emil Reuter]]"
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
syl-icon: 🚲
created: 2025-09-27
updated: 2025-09-28
demo: true
---

<div class="syl-aurora"></div>

```sylvics-view
EntityDashboardHero
```
