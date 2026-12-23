---
type: travel
Status: Completed
Purpose: Vacation
Departure: 2023-05-05
Return: 2023-05-08
Duration: 4 days, 3 nights
Budget: 450
Review: |-
  A long weekend in May 2023. **The occasion: ten years since graduation.** [[Noor Haddad]], [[Sunniva Dahl]] and me, **one hill and a lot of bookshops**. Filed in January 2025 with the other old trips.

  We climbed Arthur's Seat on the Saturday in a wind that removed Sunniva's hat and most of the conversation. From the top [[🏙️ Edinburgh]] looks like two cities that have agreed to share a valley. The rest of the weekend was second-hand bookshops, in each of which Noor found a typo on a spine and Sunniva asked the owner how people actually browse.

  What I took home:

  - Seven books, of which I have read two.
  - The observation, from Noor, that ten years on we each do the job we were already doing in seminars: she edits, Sunniva asks, I make lists.
  - A resolution to do this every year, kept zero times since.

  The flat, and the peace treaty over its one bathroom, is in [[🛏️ Edinburgh three-bed flat]]. Country notes in [[🌍 United Kingdom]].
Itinerary:
  - day: Fri
    date: 2023-05-05
    location: Edinburgh
    notes: Arrived by early evening. Keys, supper, an argument about whether we were ever really that young.
  - day: Sat
    date: 2023-05-06
    location: Edinburgh
    notes: Arthur's Seat in wind. Bookshops in the afternoon, three of them.
  - day: Sun
    date: 2023-05-07
    location: Edinburgh
    notes: The Old Town on foot, slowly. More bookshops. Sunniva cooked.
  - day: Mon
    date: 2023-05-08
    location: Edinburgh
    notes: Late breakfast, one last shop, home.
Logistics:
- fact: Travel
  value: Flights, each booked separately, all three on the same plane by accident
- fact: Stay
  value: A rented three-bedroom flat in the Old Town, three nights
- fact: Split
  value: Everything three ways, settled by Sunniva's spreadsheet on the Tuesday
Companions:
  - "[[Noor Haddad]]"
  - "[[Sunniva Dahl]]"
Destinations:
  - "[[🏙️ Edinburgh]]"
  - "[[🌍 United Kingdom]]"
Maintenance_Log:
  - date: 2023-05-05
    cost: 165
    text: Flights, my seat
  - date: 2023-05-05
    cost: 140
    text: My third of the flat
  - date: 2023-05-06
    cost: 38
    text: Books, day one
  - date: 2023-05-07
    cost: 46
    text: Books, day two, and I am not sorry
  - date: 2023-05-08
    cost: 55
    text: My third of food and the kitty
Highlights:
  - highlight: Arthur's Seat in wind
    notes: The hat was never recovered
  - highlight: Seven books
    notes: Carried home in a bag that was not designed for it
  - highlight: Sunday supper in the flat
    notes: Three people, one pan, ten years
Gallery:
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/3. ✈️ Travel & Logistics/1. Travels/Edinburgh with Noor and Sunniva - Photo 1.jpg
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/3. ✈️ Travel & Logistics/1. Travels/Edinburgh with Noor and Sunniva - Photo 2.jpg
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/3. ✈️ Travel & Logistics/1. Travels/Edinburgh with Noor and Sunniva - Photo 3.jpg
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/3. ✈️ Travel & Logistics/1. Travels/Edinburgh with Noor and Sunniva - Photo 4.jpg
Resources: []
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
syl-icon: 📚
Resources_Urls: []
Banner: "[[99 - Meta/4. Attachments/3. Sylvics Art/Banners/Travel - Edinburgh with Noor and Sunniva Banner.png]]"
created: 2025-01-12
updated: 2025-01-19
demo: true
---

```sylvics-view
EntityDashboardHero
```
