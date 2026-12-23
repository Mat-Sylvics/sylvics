---
type: travel
Status: Completed
Purpose: Conference
Departure: 2024-06-12
Return: 2024-06-13
Duration: 2 days, 1 night
Budget: 40
Review: |-
  Two days in June 2024, 12 to 13 June, at a product conference paid for by [[🏢 Halden Freight Systems]]. Filed in January 2025; kept short because most of what I learned is in older notebooks I am not migrating.

  Three things survived:

  1. **A morning on a hired bike** before the talks, along the canals while the city was still putting its chairs out. The best hour of the trip and nothing to do with product management.
  2. One talk on discovery that I still use. The rest was slides about slides.
  3. **Running into [[Anouk Visser]] on the Routewise stand.** She had left Halden the year before and neither of us knew the etiquette. We had the coffee anyway. She told me nothing about Routewise and I told her nothing about the pilot, and it was a good conversation.

  > [!note] Added in November 2025
  > That coffee is why her half-offer this month did not come out of nowhere. I said no and was glad to be asked.

  The room is in [[🛏️ Amsterdam conference hotel]]; the city in [[🏙️ Amsterdam]]; the country in [[🌍 Netherlands]].
Itinerary:
  - day: Day 1
    date: 2024-06-12
    location: Amsterdam
    notes: Morning flight, train into the centre. Talks from eleven. The Routewise stand, and coffee with Anouk at four.
  - day: Day 2
    date: 2024-06-13
    location: Amsterdam
    notes: Bike at 07:00 for an hour. Talks until three. Evening flight home.
Logistics:
- fact: Travel
  value: Flight, then the airport train to the centre; booked by Halden
- fact: Stay
  value: One night in a canal-side business hotel
- fact: Bike
  value: Hired from the hotel for the morning
Companions:
  - "[[Anouk Visser]]"
Destinations:
  - "[[🏙️ Amsterdam]]"
  - "[[🌍 Netherlands]]"
Maintenance_Log:
  - date: 2024-06-12
    cost: 9
    text: Two coffees by the Routewise stand. I paid; she objected
  - date: 2024-06-13
    cost: 14
    text: Bike hire from the hotel, one morning
  - date: 2024-06-13
    cost: 11
    text: Airport sandwich. Everything else went through Halden
Highlights:
  - highlight: An hour on a hired bike
    notes: 07:00, the canals, chairs still stacked outside the cafés
  - highlight: The one talk on discovery
    notes: The only page of the conference notebook I still open
  - highlight: Coffee with Anouk
    notes: Nothing said about Routewise, nothing said about the pilot, and a good conversation
Gallery:
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/3. ✈️ Travel & Logistics/1. Travels/Amsterdam product conference - Photo 1.jpg
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/3. ✈️ Travel & Logistics/1. Travels/Amsterdam product conference - Photo 2.jpg
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/3. ✈️ Travel & Logistics/1. Travels/Amsterdam product conference - Photo 3.jpg
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/3. ✈️ Travel & Logistics/1. Travels/Amsterdam product conference - Photo 4.jpg
Resources:
- '[[🏢 Routewise]]'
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
syl-icon: 🚲
Resources_Urls: []
Banner: "[[99 - Meta/4. Attachments/3. Sylvics Art/Banners/Travel - Amsterdam product conference Banner.png]]"
created: 2025-01-12
updated: 2025-11-27
demo: true
---

```sylvics-view
EntityDashboardHero
```
