---
type: geography
Status: Visited
Type: Region
Hemisphere: Northern
Rating: "5"
Logistics:
  - fact: From Port Vellan
    value: About two hours by car, north-east
  - fact: How we went
    value: Two cars from Marsh End, eight people
  - fact: Sleep
    value: "The climbers' hut below the edge: sixteen bunks, one stove"
  - fact: When
    value: Dry spells from April to October
  - fact: After rain
    value: Wait a full day. Longer in the gullies
  - fact: Bring
    value: Earplugs, a brush, more skin than you think you need
Highlights:
  - highlight: Topping out
    notes: Hands on grass, then standing up into wind
  - highlight: The warm-up traverse
    notes: Dario named it after a pasta shape before anyone had finished it
  - highlight: The top of the edge before breakfast
    notes: Walked the whole length on Sunday with a mug
  - highlight: Pavel reading the rock
    notes: He looked at a blank wall and pointed at five holds
Session_Logs:
  - date: 2025-09-21
    cost: 0
    text: Three more routes. Asleep in the back of Caleb's car by the first roundabout.
  - date: 2025-09-20
    cost: 48
    text: First route on real rock. Hut 28, share of the dinner 20.
Companions:
  - "[[Caleb Ostrow]]"
  - "[[Hana Kobayashi]]"
Gallery:
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/1. 🗺️ Regions & Cities/3. 🏞️ Regions & Natural Wonders/Sarn Ridge - Photo 1.jpg
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/1. 🗺️ Regions & Cities/3. 🏞️ Regions & Natural Wonders/Sarn Ridge - Photo 2.jpg
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/1. 🗺️ Regions & Cities/3. 🏞️ Regions & Natural Wonders/Sarn Ridge - Photo 3.jpg
Resources:
  - "[[📂 First outdoor climbing weekend at Sarn Ridge]]"
  - "[[🔭 How sandstone climbs differently]]"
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
  *Fictional, like everything within two hours of home.*

  A sandstone edge two hours north-east of Port Vellan: a long broken line of crag above sheep fields, facing south-west, with a bunk hut underneath it. It is the nearest outdoor climbing there is, and I had wanted to go since 2023. See [[⭐ Climb at Sarn Ridge]], now ticked.

  I first stood under it on **20 September 2025**, eight days after Ilse discharged the finger. The weekend is [[✈️ Sarn Ridge climbing weekend]]. Three years of [[🪁 Bouldering]] on plastic had taught me colours and tape. Up here there are neither. The holds are wherever your feet say they are, and the rock is rounded, sandy and warm when the sun has been on it. I read [[🔭 How sandstone climbs differently]] beforehand and understood about a third of it until my hands were on the stuff.

  - We started on the Lower Tier, where the landings are flat and nobody is watching.
  - **I topped out on a grade I would be embarrassed by indoors.** Best climb of the year.
  - Pavel Dvořák, the instructor, spent Sunday morning teaching us to read it: look for where the rain has been.
  - Never climb it wet. The rock is soft and breaks, and then it is gone for everybody.

  That last point is why I sent 30 euros to the [[💸 Sarn Ridge access fund]] the week after.

  **Before and after**

  - [[🛏️ Sarn Ridge climbers' hut]]
  - [[🔭 How sandstone climbs differently]]
  - [[⭐ Climb at Sarn Ridge]]
  - [[💸 Sarn Ridge access fund]]
  - [[📂 First outdoor climbing weekend at Sarn Ridge]]
  - [[🌳 Lower Tier at Sarn Ridge]]
tags:
  - region
  - geography
Dashboard_Prefix: REGION
Dashboard_Prefix_Color: "#6ee7b7"
syl-icon: 🧗
Resources_Urls: []
Banner: "[[99 - Meta/4. Attachments/3. Sylvics Art/Banners/Region - Sarn Ridge Banner.png]]"
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Regions - Trail Camp.png
created: 2025-07-30
updated: 2025-09-28
demo: true
---

```sylvics-view
EntityDashboardHero
```
