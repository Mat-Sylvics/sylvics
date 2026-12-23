---
type: geography
Status: Native
Type: Valley
Hemisphere: Northern
Rating: "4"
Logistics:
  - fact: Train
    value: The 07:42 from Central; ninety minutes
  - fact: Sit
    value: Left side going up, for the river
  - fact: Signal
    value: None for the middle half of the journey
  - fact: Stops
    value: Four, of which two are request stops
  - fact: Floods
    value: Most Februaries; the line stays open, the meadows do not
Highlights:
  - highlight: The bend
    notes: Ten minutes before Averley, left side
  - highlight: Herons in the water meadows
    notes: Winter mornings
  - highlight: The painted lock cottage
    notes: Blue door, geraniums, a dog
  - highlight: Mist in the narrow part
    notes: October, when the 07:42 runs through it rather than under it
Session_Logs:
  - date: 2025-12-24
    cost: 0
    text: Christmas Eve on the 07:42. Frost on the meadows.
  - date: 2025-06-20
    cost: 38
    text: Up again after Mum's knee. Subscribers arriving on my phone until the signal went.
  - date: 2025-04-18
    cost: 0
    text: Easter. Finished a book about misleading charts before the second lock.
Companions:
  - "[[Freya Nilsen]]"
  - "[[Agnes Castellan]]"
Gallery:
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/1. 🗺️ Regions & Cities/3. 🏞️ Regions & Natural Wonders/Vell Valley - Photo 1.jpg
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/1. 🗺️ Regions & Cities/3. 🏞️ Regions & Natural Wonders/Vell Valley - Photo 2.jpg
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/1. 🗺️ Regions & Cities/3. 🏞️ Regions & Natural Wonders/Vell Valley - Photo 3.jpg
Resources:
  - "[[🏙️ Averley]]"
  - "[[🕰️ Swimming the river with Freya]]"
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
  - Region
  - National Park
  - Mountain Range
  - Coast
  - Valley
  - Island
  - Lake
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
  groupByKind: true
  hideEmpty: true
  fill: true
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
  *Fictional.* The river valley between [[🏙️ Averley]] and Port Vellan, which the 07:42 from [[🚉 Port Vellan Central Station]] follows for ninety minutes.

  I have made this journey several hundred times and could draw it. Leaving the city the line runs beside the river through **water meadows**, flat and often flooded in February, with herons standing in them like umbrellas somebody forgot. Then the **two locks**, each with a keeper's cottage, one painted and one not. Then the valley narrows, the signal goes, and for the middle half hour there is nothing to do but work or look.

  And about ten minutes before Averley there is **the bend**. The river swings wide under a row of alders and there is a shelf of gravel on the inside. That is where Freya and I swam, every summer, and where in 2004 we went all the way across. See [[🕰️ Swimming the river with Freya]].

  I look up from whatever I am doing at the bend. Every time. Jonas has noticed and does not comment.

  **Still want to do**

  - **Walk it.** There is a path the whole way and I have only ever seen it through glass.
  - Get off at one of the request stops, for no reason.
  - Swim at the bend in summer, as an adult, with Freya, with shoes waiting on the right bank this time.
tags:
  - region
  - geography
Dashboard_Prefix: REGION
Dashboard_Prefix_Color: "#6ee7b7"
syl-icon: 🚆
Resources_Urls: []
Banner: "[[99 - Meta/4. Attachments/3. Sylvics Art/Banners/Region - Vell Valley Banner.png]]"
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Regions - Trail Camp.png
created: 2025-01-05
updated: 2025-12-28
demo: true
---

```sylvics-view
EntityDashboardHero
```
