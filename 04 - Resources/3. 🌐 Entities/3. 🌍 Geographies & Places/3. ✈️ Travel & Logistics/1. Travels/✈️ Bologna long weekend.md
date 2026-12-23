---
type: travel
Status: Completed
Purpose: Vacation
Departure: 2019-10-11
Return: 2019-10-13
Duration: 3 days, 2 nights
Budget: 700
Review: 'Three days in October 2019, 11 to 13 October: the first trip with [[Jonas Reuter]] and the first holiday after the worst spring. I am filing it in January 2025 from memory and one envelope of receipts.


  What I remember is **arcades**. [[🏙️ Bologna]] is a city you can cross in the rain without an umbrella, and we did, twice. Jonas photographed column capitals and explained the proportions of every portico until I asked him to explain only the good ones. On the Saturday we walked the long covered climb up to San Luca, which is all arches and no shade from yourself.


  We ate very well and very simply. I slept. That was most of the point.


  > [!note] Why this one is kept

  > It was the first time since March of that year that a whole day went by without my checking how I was.


  The room is in [[🛏️ Bologna room near the two towers]]. Country notes in [[🌍 Italy]].


  The costs are from the envelope, so they are the ones that left paper behind.'
Itinerary:
  - day: Day 1
    date: 2019-10-11
    location: Bologna
    notes: Arrived in the afternoon. Found the room, then the towers, then dinner.
  - day: Day 2
    date: 2019-10-12
    location: Bologna
    notes: The portico walk up to San Luca and back. Legs finished by four. A long lunch that became dinner.
  - day: Day 3
    date: 2019-10-13
    location: Bologna
    notes: The market streets in the morning, coffee standing up, evening flight home.
Logistics:
  - fact: Travel
    value: Flights, booked by Jonas three weeks before
  - fact: Stay
    value: A third-floor room in the centre, two nights
  - fact: On foot
    value: Everything. We did not use a bus once
Companions:
  - "[[Jonas Reuter]]"
Destinations:
  - "[[🏙️ Bologna]]"
  - "[[🌍 Italy]]"
Maintenance_Log:
  - date: 2019-09-20
    cost: 236
    text: Flights for two, booked by Jonas; I paid him back half
  - date: 2019-10-11
    cost: 190
    text: The room, two nights
  - date: 2019-10-11
    cost: 58
    text: Dinner near the towers
  - date: 2019-10-12
    cost: 84
    text: The long lunch that became dinner
  - date: 2019-10-13
    cost: 27
    text: Market, coffee standing up, a wedge of cheese for the plane
Highlights:
  - highlight: The climb to San Luca
    notes: Hundreds of arches, one after another, uphill
  - highlight: Rain under the porticoes
    notes: Dry feet in a downpour
  - highlight: Tagliatelle, twice
    notes: Same place, both nights, no regrets
  - highlight: Sleeping
    notes: Nine hours, then ten
Gallery:
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/3. ✈️ Travel & Logistics/1. Travels/Bologna long weekend - Photo 1.jpg
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/3. ✈️ Travel & Logistics/1. Travels/Bologna long weekend - Photo 2.jpg
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/3. ✈️ Travel & Logistics/1. Travels/Bologna long weekend - Photo 3.jpg
Resources: []
Related_Files: []
Header_Schema:
  - color: "#3b82f6"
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
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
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
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: ⏳
    label: Departure
    key: Departure
    type: timeline
    options: []
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 📅
    label: Return
    key: Return
    type: date
    options: []
    formula: ""
    folder: ""
    hideZero: false
    subFormula: "const d = String(p.Duration ?? '').trim(); if (d) return d; const a = window.moment(String(p.Departure ?? '').slice(0, 10), 'YYYY-MM-DD', true), b = window.moment(String(p.Return ?? '').slice(0, 10), 'YYYY-MM-DD', true); if (!a.isValid() || !b.isValid() || b.isBefore(a)) return 'How long?'; const n = b.diff(a, 'days'); return n ? (n + 1) + ' days, ' + n + (n === 1 ? ' night' : ' nights') : 'One day';"
    subFields:
      - key: Duration
        label: How long
        type: text
    subTitle: How long
  - color: "#e5e7eb"
    icon: 💰
    label: Budget
    key: Budget
    type: currency
    options: []
    formula: ""
    folder: ""
    hideZero: false
    subFormula: "const L = Array.isArray(p.Maintenance_Log) ? p.Maintenance_Log : []; const s = L.reduce((a, l) => a + (parseFloat(l && l.cost) || 0), 0); const f = (n) => cur + n.toLocaleString('en-GB', { maximumFractionDigits: 2 }); if (!s) return /planning|booked/i.test(String(p.Status ?? '')) ? 'nothing spent yet' : 'nothing spent'; const b = parseFloat(p.Budget) || 0; return f(s) + ' spent' + (b && s > b ? ' · ' + f(s - b) + ' over' : '');"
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
syl-icon: 🍝
Resources_Urls: []
Banner: "[[99 - Meta/4. Attachments/3. Sylvics Art/Banners/Travel - Bologna long weekend Banner.png]]"
created: 2025-01-12
updated: 2025-01-12
demo: true
---

```sylvics-view
EntityDashboardHero
```
