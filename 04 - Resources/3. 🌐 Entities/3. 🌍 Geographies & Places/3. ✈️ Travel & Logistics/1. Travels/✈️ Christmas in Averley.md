---
type: travel
Status: Completed
Purpose: Family
Departure: 2025-12-24
Return: 2025-12-27
Duration: 4 days, 3 nights
Budget: 120
Review: |-
  Four days at Mum's, 24 to 27 December. The plan for the first day is in [[🗓️ Christmas Eve in Averley]]; this note is the trains, the presents and who slept where.

  We took the 07:42 on Christmas Eve with one bag too many. By the afternoon I had done the thing I have meant to do for six years: stood beside [[Agnes Castellan]] at the stove and **written down the stew**, with quantities, over her objection that there are no quantities.

  Christmas Day was lunch for seven and then the fact of the year: Mum walked to the river **without the stick**, six months after the knee. Nobody said anything. [[Ines Castellan]] looked at me over her head.

  Boxing Day was nothing and a jigsaw, and I have recorded *nothing* as a win. On the 27th [[Freya Nilsen]] was home from Toronto and we had dinner as if it had been a fortnight rather than two years. Late train back.

  > [!note] For next year
  > Three nights is right. The fourth day we would all have started tidying each other.

  **Who slept where**

  - **Mum:** her own room, as always.
  - **Jonas and me:** my old room, in a bed built for one teenager and now holding two adults and a hot-water bottle.
  - **Ines and Mateo:** the sofa bed in the front room on the 24th and 25th, then back to Brannock for her shift.
  - **Odile:** two streets away in her own bed, arriving each morning before anyone was dressed.

  The heating goes off at 22:00 and no one has ever found the override.

  **The presents list**

  - Mum: a reading lamp for the armchair, and the large-print atlas she will say she does not need.
  - Ines: proper walking socks, two pairs.
  - [[Mateo Varga|Mateo]]: a pepper mill, because he cooks.
  - Odile Marchetti: the tin of biscuits she pretends to share.
  - Jonas: wrapped at home, carried in his own bag without knowing.
  - Freya: a paperback and a print from the Lisbon rolls.
  - Edith: left with her before we went.
  - *Not done:* a card for Mum's neighbour.

  One grim session at [[🏋️ Averley Leisure Centre]] is not described here. The town is in [[🏙️ Averley]]; the platform Mum waits on is [[🚉 Averley Station]].
Itinerary:
- day: Wed 24
  date: 2025-12-24
  location: Averley
  notes: 07:42 from Central. Mum at the door in an apron. Wrote down the stew. The walk along the river before dark.
- day: Thu 25
  date: 2025-12-25
  location: Averley
  notes: Walk before breakfast. Lunch for seven. Mum to the river and back without the stick.
- day: Fri 26
  date: 2025-12-26
  location: Averley
  notes: Nothing. A jigsaw of a harbour, 1,000 pieces, sky unfinished.
- day: Sat 27
  date: 2025-12-27
  location: Averley
  notes: Walk before breakfast. Freya's homecoming dinner. Late train home.
Logistics:
  - fact: Out
    value: 07:42 from Port Vellan Central, ninety minutes, quiet carriage
  - fact: Back
    value: Last train on the 27th, seats reserved
  - fact: Leave
    value: 22 to 24 December, then the holidays
  - fact: At home
    value: Edith has the key; Pallet has Edith
  - fact: Bring
    value: The good knife, wrapped; Mum's are decorative
Companions:
  - "[[Jonas Reuter]]"
  - "[[Agnes Castellan]]"
  - "[[Ines Castellan]]"
  - "[[Mateo Varga]]"
  - "[[Freya Nilsen]]"
Destinations:
  - "[[🏙️ Averley]]"
  - "[[🏞️ Vell Valley]]"
Maintenance_Log:
- date: 2025-12-24
  cost: 76
  text: Two returns to Averley, 38 each, seats reserved. Through the joint account with Jonas
Highlights:
  - highlight: The stew exists on paper
    notes: Six years of meaning to
  - highlight: Without the stick
    notes: To the river and back, on Christmas Day
  - highlight: Freya in person
    notes: Ten-minute voice notes do a lot, and not this
  - highlight: A day of nothing
    notes: Recorded as a win
Gallery:
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/3. ✈️ Travel & Logistics/1. Travels/Christmas in Averley - Photo 1.jpg
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/3. ✈️ Travel & Logistics/1. Travels/Christmas in Averley - Photo 2.jpg
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/3. ✈️ Travel & Logistics/1. Travels/Christmas in Averley - Photo 3.jpg
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/3. ✈️ Travel & Logistics/1. Travels/Christmas in Averley - Photo 4.jpg
Resources:
- '[[🥘 Agnes''s beef and barley stew]]'
- '[[🏡 House on Weir Lane]]'
Related_Files: []
Header_Schema:
- color: '#3b82f6'
  icon: 🚦
  label: Status
  key: Status
  type: select
  options:
  - Planning
  - Booked
  - In Progress
  - Completed
  - Cancelled
  formula: ''
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: 🏷️
  label: Purpose
  key: Purpose
  type: select
  options:
  - Vacation
  - Business
  - Conference
  - Relocation
  - Family
  - Adventure
  formula: ''
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: ⏳
  label: Departure
  key: Departure
  type: timeline
  options: []
  formula: ''
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: 📅
  label: Return
  key: Return
  type: date
  options: []
  formula: ''
  folder: ''
  hideZero: false
  subFormula: 'const d = String(p.Duration ?? '''').trim(); if (d) return d; const a = window.moment(String(p.Departure ?? '''').slice(0, 10), ''YYYY-MM-DD'', true), b = window.moment(String(p.Return ?? '''').slice(0, 10), ''YYYY-MM-DD'', true); if (!a.isValid() || !b.isValid() || b.isBefore(a)) return ''How long?''; const n = b.diff(a, ''days''); return n ? (n + 1) + '' days, '' + n + (n === 1 ? '' night'' : '' nights'') : ''One day'';'
  subFields:
  - key: Duration
    label: How long
    type: text
  subTitle: How long
- color: '#e5e7eb'
  icon: 💰
  label: Budget
  key: Budget
  type: currency
  options: []
  formula: ''
  folder: ''
  hideZero: false
  subFormula: 'const L = Array.isArray(p.Maintenance_Log) ? p.Maintenance_Log : []; const s = L.reduce((a, l) => a + (parseFloat(l && l.cost) || 0), 0); const f = (n) => cur + n.toLocaleString(''en-GB'', { maximumFractionDigits: 2 }); if (!s) return /planning|booked/i.test(String(p.Status ?? '''')) ? ''nothing spent yet'' : ''nothing spent''; const b = parseFloat(p.Budget) || 0; return f(s) + '' spent'' + (b && s > b ? '' · '' + f(s - b) + '' over'' : '''');'
Dashboard_Layout:
- color: '#3b82f6'
  icon: 📋
  label: Overview
  key: ''
  type: tab_marker
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#3b82f6'
  icon: 📍
  label: DESTINATIONS
  key: Destinations
  type: link_list
  folder: 04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places
  options: []
  options2: []
  width: 100%
  hideZero: true
  allowCreate: true
- color: '#3b82f6'
  icon: 📝
  label: MY TAKE
  key: Review
  type: textarea
  folder: ''
  options: []
  options2: []
  width: 50%
  hideZero: false
  allowCreate: true
  autoHeight: true
- color: '#3b82f6'
  icon: ✨
  label: HIGHLIGHTS
  key: Highlights
  type: sylvics_highlights
  folder: ''
  options: []
  options2: []
  width: 50%
  hideZero: false
  allowCreate: true
- color: '#3b82f6'
  icon: 🗺️
  label: ITINERARY
  key: Itinerary
  type: sylvics_itinerary
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#3b82f6'
  icon: 🧾
  label: Details
  key: ''
  type: tab_marker
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#3b82f6'
  icon: 🧳
  label: LOGISTICS
  key: Logistics
  type: sylvics_logistics
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#3b82f6'
  icon: 📷
  label: PHOTOS
  key: Gallery
  type: gallery
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#3b82f6'
  icon: 🗓️
  label: Log
  key: ''
  type: tab_marker
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#3b82f6'
  icon: 💰
  label: EXPENSES
  key: Maintenance_Log
  type: maintenance_log
  folder: ''
  options: []
  options2: []
  width: 50%
  hideZero: false
  allowCreate: true
  countWord: expense
  countWords: expenses
  addLabel: + ADD AN EXPENSE
  addTitle: Add an expense
  editTitle: Edit expense
  textLabel: What it was for
  emptyText: Nothing spent yet.
- color: '#3b82f6'
  icon: 👤
  label: WITH
  key: Companions
  type: link_list
  folder: 04 - Resources/3. 🌐 Entities/1. 👥 People/👤 Contacts
  options: []
  options2: []
  width: 50%
  hideZero: true
  allowCreate: true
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
  slimEmpty: true
- color: '#3b82f6'
  icon: 🔗
  label: Links
  key: ''
  type: tab_marker
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#3b82f6'
  icon: 📍
  label: PLACES ON THIS TRIP
  key: ''
  type: link_table
  folder: ''
  options:
  - in=04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places
  - skip=1. Travels
  - skip=Masterpage
  - direction=both
  - column=Place:file
  - column=Kind:folder
  - column=Type:Type
  - column=Rating:Rating
  - sort=folder
  - limit=40
  - empty=No place is linked to this trip yet.
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#3b82f6'
  icon: 📚
  label: RESOURCES
  key: Resources
  type: resource_grid
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
  noStretch: true
  fill: true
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
  hideEmpty: true
  fill: true
  notInText: true
- color: '#3b82f6'
  icon: ⏹️
  label: END OF TABS
  key: ''
  type: end_tabs
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Dashboard_Header_Color: "#3b82f6"
Strip_Emojis: true
Inherit_Blueprint: ""
cssclasses:
  - sylvics-dashboard
sylvics-up: "[[0. Travel Masterpage]]"
sylvics-fullscreen: true
tags:
  - travel
  - trip
Dashboard_Prefix: TRIP
Dashboard_Prefix_Color: "#93c5fd"
syl-icon: 🎄
Resources_Urls: []
Banner: "[[99 - Meta/4. Attachments/3. Sylvics Art/Banners/Travel - Christmas in Averley Banner.png]]"
created: 2025-12-24
updated: 2025-12-28
demo: true
---

```sylvics-view
EntityDashboardHero
```
