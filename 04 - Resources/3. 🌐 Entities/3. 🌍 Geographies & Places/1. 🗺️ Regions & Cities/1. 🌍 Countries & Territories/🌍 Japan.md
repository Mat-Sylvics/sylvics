---
type: geography
Status: Bucket List
Type: Island Nation
Hemisphere: Eastern
Rating: "5"
Logistics:
  - fact: Capital
    value: Tokyo
  - fact: Language
    value: Japanese; I have none
  - fact: Currency
    value: Yen
  - fact: Time
    value: Eight hours ahead of Port Vellan in winter, seven in summer
  - fact: When
    value: Autumn 2026, inside the sabbatical
  - fact: How long
    value: Three weeks
  - fact: Paid from
    value: What is left of the sabbatical fund after rent
Highlights:
  - highlight: A ten-seat counter
    notes: Any one, not the famous one
  - highlight: Kyoto on foot
    notes: Jonas wants the timber temples; I want to watch him look at joints
  - highlight: A long local line through mountains
    notes: The slow train, with a window and a boxed lunch
  - highlight: A public bath
    notes: To find out whether I can sit still
  - highlight: The trees
Session_Logs:
  - {"date": "2025-01-05", "text": "No visit yet. Moved the wish over from the old notes and gave the country its own page."}
  - {"date": "2024-02-10", "text": "Wrote the wish down for the first time: three weeks, by train."}
Companions:
  - "[[Jonas Reuter]]"
Gallery: []
Resources:
  - "[[⭐ Three weeks in Japan by train]]"
  - "[[🍿 Jiro Dreams of Sushi]]"
  - "[[🍿 Perfect Days]]"
  - "[[Japan by train, places list]]"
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
  Not visited. This note collects what I want to see and why, so that the wish stays specific. The wish itself is [[⭐ Three weeks in Japan by train]], written in February 2024 and moved here with the rest.

  Four main islands and thousands of small ones. The high-speed railway has run since 1964.

  **The plan, such as it is:** three weeks in the sabbatical autumn, by rail the whole way, with [[Jonas Reuter]] joining for the middle if his practice lets him go. *If the fund stretches.* On 21 December I did the sum that turned six months into four, and this trip is the first thing that sum looks at.

  **Why this one**

  Two films, mostly.

  - [[🍿 Jiro Dreams of Sushi]]: a man who has done one thing for seventy years and still thinks he is not good enough at it. I watched it the weekend after my birthday and wanted to see a counter like that with my own eyes, from the cheap side.
  - [[🍿 Perfect Days]]: a man who cleans public toilets in Tokyo, properly, and looks at trees. It was the afternoon the low weeks started to lift. I would like to see the trees.

  And one thing that is not a film: **a railway that apologises for a delay of one minute**. I work on exceptions. I want to stand on a platform where there are none.
tags:
  - country
  - geography
Dashboard_Prefix: COUNTRY
Dashboard_Prefix_Color: "#6ee7b7"
syl-icon: 🚄
Resources_Urls: []
Banner: "[[99 - Meta/4. Attachments/3. Sylvics Art/Banners/Country - Japan Banner.png]]"
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Countries - Map Table.png
created: 2025-01-05
updated: 2025-12-21
demo: true
---

```sylvics-view
EntityDashboardHero
```
