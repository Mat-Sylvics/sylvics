---
type: geography
Status: Planning
Type: Country
Hemisphere: Northern
Rating: "4"
Logistics:
  - fact: Capital
    value: Copenhagen
  - fact: Language
    value: Danish; Noor says nobody lets you practise
  - fact: Currency
    value: Danish krone
  - fact: Time
    value: Same as Port Vellan
  - fact: How I would go
    value: Train, one change, a long day each way
  - fact: Passport
    value: Valid; expires July 2026
Highlights:
  - highlight: Noor's desk
    notes: She says it faces a courtyard with forty bicycles in it
  - highlight: The harbour, on foot
    notes: Her promise for the Saturday
  - highlight: A bookshop
    notes: Inevitable, with those two words in either order
Session_Logs:
  - {"date": "2025-12-14", "text": "Priced the trains for February. Nothing booked."}
  - {"date": "2025-10-12", "text": "No visit yet. Noor's train left and this note was opened the same evening, with a temperature."}
Companions:
  - "[[Noor Haddad]]"
Gallery: []
Resources:
  - "[[🗓️ Visit Noor in Copenhagen]]"
Related_Files: []
Header_Schema:
- color: '#10b981'
  icon: 🚦
  label: Status
  key: Status
  type: select
  options:
  - Planning
  - Visited
  - Bucket List
  - Native
  formula: ''
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: 🏷️
  label: Type
  key: Type
  type: select
  options:
  - Country
  - Territory
  - Island Nation
  formula: ''
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: ⭐
  label: Rating
  key: Rating
  type: stars
  options:
  - 1
  - 2
  - 3
  - 4
  - 5
  formula: ''
  folder: ''
  hideZero: false
  whenLabel:
    key: Status
    match: ^(Bucket List|Planning)$
    label: Want it
    icon: 💭
Dashboard_Layout:
- color: '#10b981'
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
- color: '#10b981'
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
- color: '#10b981'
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
- color: '#10b981'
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
- color: '#10b981'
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
- color: '#10b981'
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
  hideEmpty: true
- color: '#10b981'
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
- color: '#10b981'
  icon: 🗒️
  label: OVER TIME
  key: Session_Logs
  type: maintenance_log
  folder: ''
  options: []
  options2: []
  width: 50%
  hideZero: false
  allowCreate: true
  addLabel: + ADD A NOTE
  addTitle: A note
  editTitle: Edit the note
  noStretch: true
  countWord: note
  countWords: notes
  totalWord: spent
  emptyText: Nothing written yet.
  textLabel: What happened
  costLabel: Spent
- color: '#10b981'
  icon: 👤
  label: PEOPLE
  key: Companions
  type: link_list
  folder: 04 - Resources/3. 🌐 Entities/1. 👥 People/👤 Contacts
  options: []
  options2: []
  width: 50%
  hideZero: true
  allowCreate: true
  noStretch: true
- color: '#10b981'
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
  hideEmpty: true
- color: '#10b981'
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
- color: '#10b981'
  icon: ✈️
  label: TRIPS
  key: ''
  type: link_table
  folder: ''
  options:
  - in=04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/3. ✈️ Travel & Logistics/1. Travels
  - skip=Masterpage
  - direction=in
  - column=Trip:file
  - column=Status:Status
  - column=Purpose:Purpose
  - column=Departure:Departure
  - sort=Departure
  - order=desc
  - limit=20
  - empty=No trip links this place yet.
  options2: []
  width: 50%
  hideZero: false
  allowCreate: true
  fill: true
  slimEmpty: true
  linkInto: Destinations
  linkFolder: 04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/3. ✈️ Travel & Logistics/1. Travels
- color: '#10b981'
  icon: 📍
  label: PLACES
  key: ''
  type: link_table
  folder: ''
  options:
  - in=04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places
  - skip=1. Travels
  - skip=Countries
  - skip=Masterpage
  - direction=in
  - column=Place:file
  - column=Kind:folder
  - column=Type:Type
  - column=Rating:Rating
  - sort=folder
  - limit=40
  - empty=No place note links here yet.
  options2: []
  width: 50%
  hideZero: false
  allowCreate: true
  hideEmpty: true
  fill: true
- color: '#10b981'
  icon: 📚
  label: RESOURCES
  key: Resources
  type: resource_grid
  folder: ''
  options: []
  options2: []
  width: 50%
  hideZero: false
  allowCreate: true
  fill: true
  noStretch: true
- color: '#10b981'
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
  hideEmpty: true
  fill: true
  groupByKind: true
- color: '#10b981'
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
Dashboard_Header_Color: "#10b981"
Strip_Emojis: true
Inherit_Blueprint: ""
cssclasses:
  - sylvics-dashboard
sylvics-up: "[[0. Regions & Cities Masterpage]]"
sylvics-fullscreen: true
Review: |-
  Not visited. Created on **12 October 2025**, the day [[Noor Haddad]] left for [[🏙️ Copenhagen]] and I waved from the platform with a temperature.

  A peninsula and a great many islands; the capital is on one of them.

  **Second-hand, from Noor's voice notes:**

  - Everybody cycles, in all weathers, upright, without looking pleased about it.
  - Coffee costs what a lunch costs here.
  - It gets dark even earlier than Port Vellan in December, and people answer that with candles.

  The rating is a guess and I have marked it as one. The plan is a long weekend in February 2026: [[🗓️ Visit Noor in Copenhagen]].

  **Before February**

  - Done: Price the trains
  - To do: Agree the weekend with Noor
  - To do: Book the trains
  - To do: Find out what a krone is worth before I buy anyone a coffee
tags:
  - country
  - geography
Dashboard_Prefix: COUNTRY
Dashboard_Prefix_Color: "#6ee7b7"
syl-icon: 🚲
Resources_Urls: []
Banner: "[[99 - Meta/4. Attachments/3. Sylvics Art/Banners/Country - Denmark Banner.png]]"
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Countries - Map Table.png
created: 2025-10-12
updated: 2025-12-14
demo: true
---

```sylvics-view
EntityDashboardHero
```
