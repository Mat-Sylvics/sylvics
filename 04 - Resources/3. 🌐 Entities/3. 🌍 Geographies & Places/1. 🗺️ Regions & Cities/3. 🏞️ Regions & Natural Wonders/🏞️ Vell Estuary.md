---
type: geography
Status: Native
Type: Coast
Hemisphere: Northern
Rating: "5"
Logistics:
  - fact: Where
    value: Through the middle of the city, widening to the sea north of it
  - fact: Tide
    value: Twice a day; the mud shows for about three hours either side of low water
  - fact: North shore
    value: Park, path, mudflats, the bird hide at Marsh End
  - fact: South bank
    value: Greywater Docks and the container terminal
  - fact: Crossing
    value: Foot ferry from Old Quay
  - fact: Wind
    value: "Yes"
Highlights:
  - highlight: Low tide at first light
    notes: The mud goes silver and then pink
  - highlight: Waders in November
    notes: Three I can name without the book
  - highlight: The terminal from a kayak
    notes: Humbling
  - highlight: Fog mornings
    notes: Ships' horns and no ships
  - highlight: The smell on the first warm day
    notes: Mud and diesel. Spring
Session_Logs:
  - date: 2025-11-23
    cost: 0
    text: Cold, and suddenly a great many of everything. One tight grey flock turning white and dark together.
  - date: 2025-08-10
    cost: 0
    text: First morning in the hide at Marsh End. Curlew, confirmed by the call.
  - date: 2025-07-26
    cost: 0
    text: An hour on the estuary wall with Edith's old binoculars, looking at birds I could not name.
  - date: 2024-09-21
    cost: 0
    text: Shoreline clean-up with the park's friends group. Eleven bags between nine of us, most of it rope.
Companions:
  - "[[Edith Brouwer]]"
  - "[[Jonas Reuter]]"
Gallery:
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/1. 🗺️ Regions & Cities/3. 🏞️ Regions & Natural Wonders/Vell Estuary - Photo 1.jpg
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/1. 🗺️ Regions & Cities/3. 🏞️ Regions & Natural Wonders/Vell Estuary - Photo 2.jpg
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/1. 🗺️ Regions & Cities/3. 🏞️ Regions & Natural Wonders/Vell Estuary - Photo 3.jpg
Resources:
  - "[[🪁 Birdwatching on the estuary]]"
  - "[[🔭 Waders of the Vell estuary]]"
  - "[[⚡ Estuary shoreline clean-up]]"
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
  *Fictional, as the city on it is.*

  The tidal mouth of the Vell, which is the reason [[🏙️ Port Vellan]] exists. Wide, brown, never still. Mudflats on the north shore, the container terminal on the south bank, a small foot ferry going between them as if it had not noticed the ships.

  I walk beside it every morning: the 2.1 km loop through [[🌳 Estuary Park]] before any screen. For years it was scenery. It smelled of mud and diesel and told me which way the wind was.

  **This year I started looking at it.**

  - In the flat weeks of July Edith lent me her old binoculars, and that became [[🪁 Birdwatching on the estuary]]. The waders come in numbers from October, working the mud at low tide in a line like people looking for a contact lens. For an hour out there, nothing needs anything from me.
  - In August, one slow morning in a hired kayak from [[🎳 Vell Paddle]] at Northbank. From water level the terminal is a wall.
  - In May I stood on a ferry on the [[🏞️ Tagus Estuary]] and compared the two all the way across. Theirs is bluer. Ours has better mud.

  The rope is still the thing I think of. At the [[⚡ Estuary shoreline clean-up]] in September 2024 nine of us filled eleven bags, and most of it was rope.

  **Still want to do**

  - Walk the north shore out to the lighthouse, which I have looked at for sixteen years.
  - A **winter high tide** at the hide, when the birds are pushed up close. Edith says dawn; of course she does.
  - Another clean-up with the park's friends group. One Saturday in 2024 does not make me a volunteer.
tags:
  - region
  - geography
Dashboard_Prefix: REGION
Dashboard_Prefix_Color: "#6ee7b7"
syl-icon: 🐦
Resources_Urls: []
Banner: "[[99 - Meta/4. Attachments/3. Sylvics Art/Banners/Region - Vell Estuary Banner.png]]"
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Regions - Trail Camp.png
created: 2025-01-05
updated: 2025-11-23
demo: true
---

```sylvics-view
EntityDashboardHero
```
