---
type: geography
Status: Native
Type: City
Hemisphere: Northern
Rating: "3"
Logistics:
  - fact: Population
    value: About 640,000
  - fact: River
    value: The Vell, tidal through the city
  - fact: Time zone
    value: Central European Time
  - fact: Currency
    value: Euro
  - fact: Getting around
    value: Tram; bicycle from April to October
  - fact: Line 4
    value: Fennick to Greywater Docks in 24 minutes; on to Marsh End since 3 March 2025
  - fact: Trains
    value: "Central Station: Averley in 90 minutes, Brannock in three hours"
  - fact: Airport
    value: Small, 35 minutes out
Highlights:
  - highlight: The estuary loop at 06:30
    notes: Mine and three dog walkers'
  - highlight: Saltmarket Hall on a Saturday
    notes: Buy the rye first; it goes by noon
  - highlight: Castle Mound on a clear Sunday
    notes: The whole city and the cranes behind it
  - highlight: The foot ferry
    notes: Old Quay to the south bank, for no reason
  - highlight: Greywater at dusk from the third floor
    notes: Cranes lit from underneath
  - highlight: June light
    notes: Still reading on the balcony at 22:00
Session_Logs:
  - date: 2025-12-28
    cost: 0
    text: The Northbank conversation, parked until 2027 by agreement.
  - date: 2025-10-12
    cost: 0
    text: Noor left from Central Station. The city is one person smaller.
  - date: 2025-09-07
    cost: 0
    text: Lunar eclipse from Castle Mound with Jonas and a flask.
  - date: 2025-03-03
    cost: 0
    text: Line 4 now runs to Marsh End. The tram stops outside the climbing wall.
Companions:
  - "[[Jonas Reuter]]"
  - "[[Noor Haddad]]"
  - "[[Caleb Ostrow]]"
  - "[[Sunniva Dahl]]"
  - "[[Edith Brouwer]]"
Gallery:
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/1. 🗺️ Regions & Cities/2. 🏙️ Cities & Metros/Port Vellan - Photo 1.jpg
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/1. 🗺️ Regions & Cities/2. 🏙️ Cities & Metros/Port Vellan - Photo 2.jpg
Resources:
  - "[[🏡 Flat on Lindgate Street]]"
  - "[[🏢 Halden Freight Systems]]"
Related_Files: []
Header_Schema:
  - color: "#10b981"
    icon: 🚦
    label: Status
    key: Status
    type: select
    options:
      - Planning
      - Visited
      - Bucket List
      - Native
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 🏷️
    label: Type
    key: Type
    type: select
    options:
      - City
      - Capital
      - Metropolis
      - Town
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 🌍
    label: Country
    key: Country
    type: folder_select
    options: []
    formula: ""
    folder: 04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/1. 🗺️ Regions & Cities/1. 🌍 Countries & Territories
    hideZero: false
    hideEmpty: true
  - color: "#e5e7eb"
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
    formula: ""
    folder: ""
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
  *A fictional city. It exists in this vault and nowhere else.*

  Home. A port city of about **640,000** on the [[🏞️ Vell Estuary]], on a north-facing coast, in Central European Time. Trams, brick tenements, a covered market, a container terminal on the south bank and a ruined keep on a hill. I came at eighteen for university and never managed to leave, which is different from deciding to stay, although by now it is both.

  It is mild and wet. In January it is dark by half past four; in June there is light until ten. The wind comes off the estuary all year and the whole city smells faintly of mud and diesel from the first warm day in March.

  **My map of it is small:**

  - [[🏡 Flat on Lindgate Street]], third floor, no lift.
  - The 2.1 km loop through [[🌳 Estuary Park]] before any screen.
  - Tram line 4 to [[🏢 Halden Freight Systems]], 24 minutes, Tuesday to Thursday.
  - [[☕ Lantern Coffee]] on Saturday at 09:00, then the wall, then [[🛒 Saltmarket Hall]] with chalk still on my hands.
  - [[🏛️ Vellan City Gallery]] on a Sunday, because it is free on Sundays and Jonas likes to stand in front of one thing for a long time.
  - [[🌳 Castle Mound]] when I need to see the whole of it at once.

  > [!note] Rating
  > Five, with the bias declared. It rains for most of October and I would still not swap it.

  **Eleven neighbourhoods**

  1. **Fennick.** Where I live: tenements, the library, the bakery, the Saturday tram to the market.
  2. **Old Quay.** The old harbour front. The Herring House and the Maritime Museum.
  3. **Saltmarket.** The covered market hall and Emil's restaurant.
  4. **Lantern Row.** Cafés and the bookshop. Noor lived here until October.
  5. **Greywater Docks.** The container terminal on the south bank, and Quay House.
  6. **Tannery District.** Converted workshops: the barbell gym, Brightwater Studio, the cinema.
  7. **University Quarter.** The college on Tuesdays, the gallery on Sundays.
  8. **Marsh End.** The climbing wall in the old tram shed, the vet, Depot 9.
  9. **Harrow Hill.** Where Theo and Marisol live, and where board games are lost.
  10. **Northbank.** The lido and the cycle path.
  11. **Castle Mound.** The hill with the ruined keep.

  I use six of these weekly and have been to Harrow Hill only for pizza and defeat.

  **Still want to do**

  Sixteen years here and I have still not:

  - Learned to tell the ships apart. Hana can read a hull from the park; I say *a blue one*.
  - Taken the tram to the end of every line, which was a plan in 2011.
  - Looked properly at Northbank as a place to live. Jonas has. That conversation is parked until 2027, by agreement, since 28 December.
tags:
  - city
  - geography
Dashboard_Prefix: CITY
Dashboard_Prefix_Color: "#6ee7b7"
syl-icon: ⚓
Resources_Urls: []
Banner: "[[99 - Meta/4. Attachments/3. Sylvics Art/Banners/City - Port Vellan Banner.png]]"
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Cities - Station Concourse.png
created: 2024-12-29
updated: 2025-12-30
demo: true
---

```sylvics-view
EntityDashboardHero
```
