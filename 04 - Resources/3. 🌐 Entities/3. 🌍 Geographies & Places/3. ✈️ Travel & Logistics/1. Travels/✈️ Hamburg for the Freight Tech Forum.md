---
type: travel
Status: Completed
Purpose: Conference
Departure: 2025-10-07
Return: 2025-10-09
Duration: 3 days, 2 nights
Budget: 50
Review: 'Work trip, 7 to 9 October, to sit on a panel at the [[🏢 Freight Tech Forum]]. Halden paid the train and the room; the forum paid an honorarium, which has its own record in [[🤝 Freight Tech Forum - 2025 panel]].


  The panel itself is written up in [[🎫 Freight Tech Forum panel]]. The short version: **one thing said badly, two said well**, and five minutes at the start where I spoke as if the room were on fire.


  Three conversations were worth the fare:


  1. A dispatcher turned product person who said every exception tool she had used was built for the manager''s screen.

  2. Soraya Nasser from Portside, in person for the first time, on what her delay feed cannot say.

  3. [[Anouk Visser]], careful as ever, on what Routewise learned from shipping alerts in June.


  I walked the warehouse district at dusk on the second evening: brick, canals, copper roofs, and a great deal of water for a city that far from the sea. More in [[🏙️ Hamburg]].


  Then the train home beside a man with a cough. I was ill from the 11th to the 19th and signed off for three days, so the honest total for this trip is two nights away and nine days of consequences.


  I travelled alone.


  **Stations, bed and stage:** out from [[🚉 Port Vellan Central Station]], in and out through [[🚉 Hamburg Hauptbahnhof]], two nights at the [[🛏️ Hamburg conference hotel]].


  **What I packed**


  - Panel notes, printed, one page.

  - The new laptop, two days old, and its charger.

  - The grey jacket.

  - Kahneman, for the train.

  - Running shoes for the morning walk.

  - *Forgotten:* throat lozenges and business cards. I missed the first more than the second.'
Itinerary:
  - day: Day 1
    date: 2025-10-07
    location: Hamburg
    notes: Train to Hamburg, arrived mid-afternoon. Speaker dinner with Clara Engel and the other panellists. Box breathing in the hotel room. Missed the lecture; Rasmus sent notes again.
  - day: Day 2
    date: 2025-10-08
    location: Hamburg
    notes: Panel on exception handling. Three useful conversations. The warehouse district on foot at dusk.
  - day: Day 3
    date: 2025-10-09
    location: Port Vellan
    notes: Sent issue 48 from the hotel desk at 07:30. Walk before breakfast. Train home, next to the cough.
Logistics:
- fact: Travel
  value: Train both ways via Hamburg Hauptbahnhof, booked by Halden
- fact: Stay
  value: Two nights in the conference hotel, booked by Halden
- fact: Organiser
  value: Clara Engel, programme lead
- fact: Honorarium
  value: 250 euros, invoiced 10 October
- fact: Missed at home
  value: Lecture 4 of the autumn module
- fact: Money
  value: Nothing went through my own account in three days. The 50 was a float for lozenges I then forgot to buy
Companions:
- '[[Anouk Visser]]'
- '[[Clara Engel]]'
Destinations:
  - "[[🏙️ Hamburg]]"
  - "[[🌍 Germany]]"
Maintenance_Log: []
Highlights:
  - highlight: The line that landed
    notes: Exceptions are the product talking. I had not planned to say it
  - highlight: The warehouse district at dusk
    notes: An hour alone after a day of name badges
  - highlight: Issue 48 from a hotel desk
    notes: Written the night before, sent on time
Gallery:
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/3. ✈️ Travel & Logistics/1. Travels/Hamburg for the Freight Tech Forum - Photo 1.jpg
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/3. ✈️ Travel & Logistics/1. Travels/Hamburg for the Freight Tech Forum - Photo 2.jpg
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/3. ✈️ Travel & Logistics/1. Travels/Hamburg for the Freight Tech Forum - Photo 3.jpg
Resources:
- '[[🎬 How to Speak]]'
- '[[Packing list, carry-on]]'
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
syl-icon: 🎤
Resources_Urls: []
Banner: "[[99 - Meta/4. Attachments/3. Sylvics Art/Banners/Travel - Hamburg for the Freight Tech Forum Banner.png]]"
created: 2025-10-07
updated: 2025-10-19
demo: true
---

```sylvics-view
EntityDashboardHero
```
