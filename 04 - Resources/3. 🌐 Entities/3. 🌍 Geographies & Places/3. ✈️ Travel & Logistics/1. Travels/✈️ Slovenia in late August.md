---
type: travel
Status: Completed
Purpose: Vacation
Departure: 2025-08-23
Return: 2025-08-31
Duration: 9 days, 8 nights
Budget: 1600
Review: |-
  Nine days with [[Jonas Reuter]], 23 to 31 August: two nights in [[🏙️ Ljubljana]], five at [[🏞️ Lake Bohinj]], one more in the city on the way out. [[Noor Haddad]] and Kwame Mensah joined us at the lake for four days.

  This is the trip that ended the low weeks of July properly. Not by fixing anything. By **swimming before breakfast for five days** and reading a novel on a jetty until it was finished.

  - The lake is cold enough to stop a thought halfway through.
  - We turned back at the saddle on the long walk when the cloud came down. Nobody argued, which I am recording because in another year I would have.
  - No newsletter on the 28th, on purpose, and nobody died.
  - On the jetty on the last evening Noor said *Copenhagen*, as a maybe. I heard it as news.

  > [!note] Why it worked
  > Everything was within 200 metres: bed, water, bread. The [[🛏️ Bohinj lakeside guesthouse]] gets most of the credit.

  Two rolls of film, for [[🪁 Film photography]].

  **Would I repeat it?** Yes, the same fortnight of the year and the same guesthouse.
Itinerary:
  - day: Day 1
    date: 2025-08-23
    location: Ljubljana
    notes: Flight in, shuttle to the old town. The market and the river.
  - day: Day 2
    date: 2025-08-24
    location: Ljubljana
    notes: Up the castle hill. Started The Remains of the Day by the river and did not look up for an hour.
  - day: Day 3
    date: 2025-08-25
    location: Lake Bohinj
    notes: Bus to the lake. Swam before dinner.
  - day: Day 4
    date: 2025-08-26
    location: Lake Bohinj
    notes: Walk to the Savica waterfall. Noor and Kwame arrived in the afternoon.
  - day: Day 5
    date: 2025-08-27
    location: Lake Bohinj
    notes: Long walk in Triglav National Park, turned back for weather at the saddle. Wet boots. A birthday message to Emil from a hut.
  - day: Day 6
    date: 2025-08-28
    location: Lake Bohinj
    notes: Swam. Read. No issue this week.
  - day: Day 7
    date: 2025-08-29
    location: Lake Bohinj
    notes: Finished the novel on the jetty. Last swim at dusk.
  - day: Day 8
    date: 2025-08-30
    location: Ljubljana
    notes: Bus back. Wrote about Stevens and what I have been waiting to be offered.
  - day: Day 9
    date: 2025-08-31
    location: Port Vellan
    notes: Flight home. Laundry. Pallet.
Logistics:
  - fact: Flights
    value: From Vellan Estuary Airport to Ljubljana, booked 29 June
  - fact: Stay, city
    value: Old-town apartment, nights 1, 2 and 8
  - fact: Stay, lake
    value: Family guesthouse 200 metres from the water, five nights
  - fact: Ljubljana to Bohinj
    value: Direct bus, about two hours each way
  - fact: Leave
    value: 25 to 29 August
  - fact: Newsletter
    value: 28 August was a planned break, announced in the issue before
Companions:
  - "[[Jonas Reuter]]"
  - "[[Noor Haddad]]"
Destinations:
  - "[[🏙️ Ljubljana]]"
  - "[[🏞️ Lake Bohinj]]"
  - "[[🏞️ Triglav National Park]]"
  - "[[🌍 Slovenia]]"
Maintenance_Log:
  - date: 2025-06-29
    cost: 296
    text: Flights to Ljubljana
  - date: 2025-06-29
    cost: 410
    text: Deposits for the apartment and the guesthouse
  - date: 2025-08-23
    cost: 48
    text: Meals
  - date: 2025-08-24
    cost: 55
    text: Meals
  - date: 2025-08-25
    cost: 78
    text: Bus to Bohinj 18, meals 60
  - date: 2025-08-26
    cost: 72
    text: Meals, the first dinner for four
  - date: 2025-08-27
    cost: 58
    text: Meals
  - date: 2025-08-28
    cost: 64
    text: Meals
  - date: 2025-08-29
    cost: 66
    text: Meals
  - date: 2025-08-30
    cost: 52
    text: Meals
Highlights:
  - highlight: The water at seven in the morning
    notes: Five days running. The only streak this year that I did not track
  - highlight: Turning back at the saddle
    notes: Cloud, wind, a unanimous vote
  - highlight: The Remains of the Day, finished on the jetty
    notes: The one novel of the year, and it did some work
  - highlight: Four at a table
    notes: Noor, Kwame, Jonas and a card game none of us knew the rules of
  - highlight: The Savica waterfall
    notes: More steps than the photographs admit
Gallery:
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/3. ✈️ Travel & Logistics/1. Travels/Slovenia in late August - Photo 1.jpg
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/3. ✈️ Travel & Logistics/1. Travels/Slovenia in late August - Photo 2.jpg
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/3. ✈️ Travel & Logistics/1. Travels/Slovenia in late August - Photo 4.jpg
Resources:
- '[[🛏️ Ljubljana old-town apartment]]'
- '[[🏞️ Julian Alps]]'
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
syl-icon: 🏊
Resources_Urls: []
Banner: "[[99 - Meta/4. Attachments/3. Sylvics Art/Banners/Travel - Slovenia in late August Banner.png]]"
created: 2025-06-29
updated: 2025-09-02
demo: true
---

```sylvics-view
EntityDashboardHero
```
