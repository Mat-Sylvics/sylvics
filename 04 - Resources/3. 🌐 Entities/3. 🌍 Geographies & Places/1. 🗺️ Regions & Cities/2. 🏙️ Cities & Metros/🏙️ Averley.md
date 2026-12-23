---
type: geography
Status: Native
Type: Town
Hemisphere: Northern
Rating: "4"
Logistics:
  - fact: From Port Vellan
    value: The 07:42 from Central, ninety minutes up the valley
  - fact: Return fare
    value: 38 euros
  - fact: Where I sleep
    value: My old room, in a bed built for one teenager
  - fact: Who meets the train
    value: Mum, on the platform, early
  - fact: Bring
    value: The good knife. Hers are decorative
  - fact: Heating
    value: Off at 22:00. Nobody has found the override
Highlights:
  - highlight: The quay on a Saturday morning
    notes: Two of the four cranes are left
  - highlight: The library window by the atlases
    notes: You can see the river from it
  - highlight: The one good bakery
    notes: Poppy-seed rolls, gone by nine
  - highlight: The river walk before breakfast
    notes: Mum's measure of her knee, and now mine
Session_Logs:
  - date: 2025-12-24
    cost: 0
    text: Christmas, four days. Wrote down the stew at last.
  - date: 2025-06-20
    cost: 38
    text: Second weekend after the knee. She was doing the stairs.
  - date: 2025-06-06
    cost: 38
    text: Hospital visiting hours, then getting her home.
  - date: 2025-04-18
    cost: 0
    text: Easter with Jonas. Helped at the reading morning on the Saturday.
Companions:
  - "[[Agnes Castellan]]"
  - "[[Freya Nilsen]]"
  - "[[Ines Castellan]]"
Gallery:
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/1. 🗺️ Regions & Cities/2. 🏙️ Cities & Metros/Averley - Photo 1.jpg
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/1. 🗺️ Regions & Cities/2. 🏙️ Cities & Metros/Averley - Photo 2.jpg
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/1. 🗺️ Regions & Cities/2. 🏙️ Cities & Metros/Averley - Photo 3.jpg
Resources:
  - "[[🕰️ Saturday mornings on the Averley quay]]"
  - "[[🕰️ Reading on the night bus]]"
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
  - City
  - Capital
  - Metropolis
  - Town
  formula: ''
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: 🌍
  label: Country
  key: Country
  type: folder_select
  options: []
  formula: ''
  folder: 04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/1. 🗺️ Regions & Cities/1. 🌍 Countries & Territories
  hideZero: false
  hideEmpty: true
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
  countWord: note
  countWords: notes
  totalWord: spent
  addLabel: + ADD A NOTE
  emptyText: Nothing written yet.
  addTitle: A note
  editTitle: Edit the note
  textLabel: What happened
  costLabel: Spent
  noStretch: true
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
  *Fictional, like everywhere else I can reach in a morning.*

  The river town ninety minutes inland where I grew up and where Mum still lives, in the [[🏡 House on Weir Lane]]. A small inland port, a library, one good bakery. Dad was a crane mechanic at the river port and on Saturday mornings he took me along the quay and named every crane, of which there were four.

  What is still there:

  - The library where [[Agnes Castellan]] worked for most of my life. The 23:10 bus home from her evening shift is [[🕰️ Reading on the night bus]].
  - The river, and the place where [[Freya Nilsen]] and I went in every summer.
  - [[🍽️ The Weighbridge Café]] on the quay, for when the house feels too full.
  - My aunt Odile Marchetti, two streets from Mum, arriving before anyone is dressed.

  **2025 here:** Easter, 18 to 21 April. Two weekends in June around Mum's knee. Then [[✈️ Christmas in Averley]], when she walked to the river without the stick, and [[🎫 Freya's homecoming dinner]] on the 27th.

  Four stars. I love it and I can do three nights.

  **Still want to do**

  - Go **when nothing is wrong and it is not a holiday**. An ordinary Wednesday.
  - Walk the valley path downstream as far as the second lock.
  - Ask Mum which of Dad's cranes was which, while she still corrects me.
tags:
  - city
  - geography
Dashboard_Prefix: CITY
Dashboard_Prefix_Color: "#6ee7b7"
syl-icon: 🌉
Resources_Urls: []
Banner: "[[99 - Meta/4. Attachments/3. Sylvics Art/Banners/City - Averley Banner.png]]"
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Cities - Station Concourse.png
created: 2025-01-05
updated: 2025-12-28
demo: true
---

```sylvics-view
EntityDashboardHero
```
