---
type: geography
Status: Visited
Type: Country
Hemisphere: Northern
Rating: "5"
Logistics:
  - fact: Capital
    value: Ljubljana
  - fact: Language
    value: Slovene
  - fact: Currency
    value: Euro
  - fact: Time
    value: Same as Port Vellan
  - fact: Flights
    value: Vellan Estuary Airport to Ljubljana, booked 29 June
  - fact: City to lake
    value: Direct bus, about two hours
  - fact: Leave used
    value: 25 to 29 August
Highlights:
  - highlight: Seven in the morning in the lake
    notes: Five days in a row, untracked
  - highlight: Turning back at the saddle
    notes: Cloud, wind, a unanimous vote
  - highlight: The market in Ljubljana
    notes: Under a colonnade, by the river
  - highlight: A novel finished on a jetty
    notes: The one novel of the year
  - highlight: The Savica waterfall
    notes: More steps than advertised
Session_Logs:
  - {"date": "2025-08-30", "text": "Bus back to Ljubljana. Wrote by the river."}
  - {"date": "2025-08-27", "text": "The long walk, shortened by weather."}
  - {"date": "2025-08-25", "text": "Bus to Bohinj 18, meals 60. In the water before dinner."}
  - {"date": "2025-08-23", "text": "Landed. Market, river, early night."}
Companions:
  - "[[Jonas Reuter]]"
  - "[[Noor Haddad]]"
Gallery:
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/1. 🗺️ Regions & Cities/1. 🌍 Countries & Territories/Slovenia - Photo 1.jpg
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/1. 🗺️ Regions & Cities/1. 🌍 Countries & Territories/Slovenia - Photo 2.jpg
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/1. 🗺️ Regions & Cities/1. 🌍 Countries & Territories/Slovenia - Photo 3.jpg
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
  Nine days, 23 to 31 August 2025: two nights in [[🏙️ Ljubljana]], five at [[🏞️ Lake Bohinj]], two long walks in [[🏞️ Triglav National Park]], one more night in the city. All of it in [[✈️ Slovenia in late August]].

  About two million people, a great deal of forest, a short Adriatic coast I did not see, and one mountain, Triglav, that is on the flag.

  **Mine:**

  - It is **small in the useful way**. Capital to alpine lake is two hours on a bus that leaves from the middle of town.
  - The lake is cold enough to stop a thought halfway through. I went in before breakfast five days running.
  - Everybody under forty spoke better English than I do before coffee, and everybody over seventy assumed German.
  - This is the trip that ended the flat weeks of July properly. I do not think the country can take all the credit, but it can take some.

  Noor and Kwame Mensah joined us at the lake for four days. We had talked about arriving by sleeper train and flew in the end, which is why [[⭐ Take a sleeper train across Europe]] is still open.

  **Still want to do**

  - The **walk we turned back from**, in settled weather and in boots that have been worn before. See [[🩹 2025-08-28 - Blistered heels in Triglav]].
  - The Soča valley, which everyone at the guesthouse breakfast table told us about.
  - The coast, all forty-odd kilometres of it.
  - Arrive **by rail** next time. I mean it.

  Would I go back? **Yes.** It is the only country on this list where I knew that before the flight home.
tags:
  - country
  - geography
Dashboard_Prefix: COUNTRY
Dashboard_Prefix_Color: "#6ee7b7"
syl-icon: 🏔️
Resources_Urls: []
Banner: "[[99 - Meta/4. Attachments/3. Sylvics Art/Banners/Country - Slovenia Banner.png]]"
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Countries - Map Table.png
created: 2025-06-29
updated: 2025-09-02
demo: true
---

```sylvics-view
EntityDashboardHero
```
