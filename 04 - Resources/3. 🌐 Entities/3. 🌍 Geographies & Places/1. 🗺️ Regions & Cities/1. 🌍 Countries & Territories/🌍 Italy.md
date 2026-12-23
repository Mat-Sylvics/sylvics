---
type: geography
Status: Visited
Type: Country
Hemisphere: Northern
Rating: "4"
Logistics:
  - fact: Capital
    value: Rome
  - fact: Language
    value: Italian
  - fact: Currency
    value: Euro
  - fact: Time
    value: Same as Port Vellan
  - fact: How we got there
    value: Flights, booked by Jonas three weeks ahead
  - fact: Recorded
    value: January 2025, from memory and an envelope of receipts
Highlights:
  - highlight: Porticoes in the rain
    notes: Dry feet across a whole city
  - highlight: The climb to San Luca
    notes: Arch after arch after arch
  - highlight: Tagliatelle, twice
    notes: Same table both nights
Session_Logs:
  - date: 2019-10-13
    text: Home from Bologna. First holiday with Jonas, survived by both parties.
  - date: 2019-10-11
    text: Arrived. Three days, one city, the only Italy I have.
Companions:
  - "[[Jonas Reuter]]"
Gallery:
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/1. 🗺️ Regions & Cities/1. 🌍 Countries & Territories/Italy - Photo 1.jpg
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/1. 🗺️ Regions & Cities/1. 🌍 Countries & Territories/Italy - Photo 2.jpg
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/1. 🗺️ Regions & Cities/1. 🌍 Countries & Territories/Italy - Photo 3.jpg
Resources: []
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
  One long weekend, October 2019, one city: [[🏙️ Bologna]]. It was the first trip with [[Jonas Reuter]] and the first holiday after the worst spring, and I know I am rating the weekend and not the country. The record is [[✈️ Bologna long weekend]].

  A long peninsula with mountains down the middle and more coastline than seems fair.

  **Mine:**

  - Coffee is drunk standing, quickly, and costs less if you do.
  - Lunch is a decision about the whole afternoon.
  - I slept nine hours and then ten. That was most of the point.

  The only Italian place in my week now is [[🍽️ Osteria Lucca]] in Fennick, which is run by people from Port Vellan and is not Italy. It is where we go on the anniversary all the same, partly because of that weekend.

  **Still want to do**

  - Anywhere **south of Bologna**. I have seen one region and have opinions about a country.
  - Jonas's list: Venice for the Scarpa buildings, which he describes with his hands.
  - A coast. Any of them.
tags:
  - country
  - geography
Dashboard_Prefix: COUNTRY
Dashboard_Prefix_Color: "#6ee7b7"
syl-icon: 🍝
Resources_Urls: []
Banner: "[[99 - Meta/4. Attachments/3. Sylvics Art/Banners/Country - Italy Banner.png]]"
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Countries - Map Table.png
created: 2025-01-12
updated: 2025-01-12
demo: true
---

```sylvics-view
EntityDashboardHero
```
