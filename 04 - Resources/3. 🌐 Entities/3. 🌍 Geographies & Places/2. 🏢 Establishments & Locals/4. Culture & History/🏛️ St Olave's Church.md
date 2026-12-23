---
type: culture
Status: "Regular"
Type: Church
Focus: Music
Neighborhood: '[[🏙️ Port Vellan|Port Vellan]], Old Quay'
Price: Free
Rating: "4"
Exhibitions:
- name: Friday lunchtime recital
  type: Recurring
  dates: Fridays 13:10, free, a plate by the door
- name: Ship models in the nave
  type: Permanent
  dates: Seven of them, hung from the roof beams
- name: The board of names
  type: Permanent
  dates: By the south door
Session_Logs:
  - date: 2025-11-28
    cost: 3
    text: No gym because of the shoulder, so music instead. Flute and harpsichord. Less my thing.
  - date: 2025-10-24
    cost: 3
    text: Solo cello, the first suite. Booked Depot 9 on the way home.
  - date: 2025-09-05
    cost: 3
    text: Piano, Satie among other things. The first one since the summer.
Companions:
  - "[[Edith Brouwer]]"
Resources: []
Related_Files: []
Header_Schema:
- color: '#eab308'
  icon: 🚦
  label: How often
  key: Status
  type: select
  options:
  - Regular
  - Want to Go
  - Visited
  - Avoid
  formula: ''
  folder: ''
  hideZero: false
  subFormula: 'const f = p.Favorite === true || p.Favorite === ''true''; return f ? ''<span style="color:#f472b6;">♥ Favourite</span>'' : ''<span style="opacity:.35;" title="Not a favourite: click to change">♡</span>'';'
  subFields:
  - key: Favorite
    label: Favourite
    type: toggle
  subTitle: Favourite
- color: '#e5e7eb'
  icon: 🏷️
  label: Type
  key: Type
  type: select
  options:
  - Museum
  - Monument
  - Art Gallery
  - Historic Site
  - Library
  - Theatre
  - Architecture
  - Church
  - Other
  formula: ''
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: 📚
  label: Focus
  key: Focus
  type: select
  options:
  - Art
  - History
  - Science
  - Nature
  - Technology
  - Music
  - Mixed
  formula: ''
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: 📍
  label: Location
  key: Neighborhood
  type: text
  options: []
  formula: ''
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: 💰
  label: Price
  key: Price
  type: price_tier
  options: []
  formula: ''
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: ⭐
  label: Rating
  key: Rating
  type: stars
  options: []
  formula: ''
  folder: ''
  hideZero: false
  whenLabel:
    key: Status
    match: ^(Want to Go|Want to Visit|Wishlist|Planning|Bucket List)$
    label: Want it
    icon: 💭
Dashboard_Layout:
- color: '#eab308'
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
- color: '#eab308'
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
- color: '#eab308'
  icon: 🎨
  label: MUST-SEES
  key: Exhibitions
  type: sylvics_exhibitions
  folder: ''
  options: []
  options2: []
  width: 50%
  hideZero: false
  allowCreate: true
- color: '#eab308'
  icon: 🗓️
  label: NEXT TIME
  key: Upcoming_Events
  type: sylvics_upcoming_events
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
  itemName: PLAN
  itemNames: plans
  hideProgress: true
  hideDone: true
  noStretch: true
  slimEmpty: true
- color: '#eab308'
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
- color: '#eab308'
  icon: 🗒️
  label: VISITS
  key: Session_Logs
  type: maintenance_log
  folder: ''
  options: []
  options2: []
  width: 50%
  hideZero: false
  allowCreate: true
  countWord: visit written down
  countWords: visits written down
  totalWord: spent
  addLabel: + ADD A VISIT
  emptyText: No visit written down yet.
  addTitle: A visit
  editTitle: Edit the visit
  textLabel: What happened
  costLabel: Spent
  noStretch: true
- color: '#eab308'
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
- color: '#eab308'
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
- color: '#eab308'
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
- color: '#eab308'
  icon: 🎟️
  label: EVENTS
  key: ''
  type: link_table
  folder: ''
  options:
  - in=03 - Areas/2. 🤝 Relationships & Social
  - skip=Masterpage
  - direction=in
  - column=Event:file
  - column=Date:Date
  - column=Status:Status
  - sort=Date
  - order=desc
  - limit=20
  - empty=No event note links this place yet.
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
  hideEmpty: true
- color: '#eab308'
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
- color: '#eab308'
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
- color: '#eab308'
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
Dashboard_Header_Color: "#eab308"
Strip_Emojis: true
Inherit_Blueprint: ""
cssclasses:
  - sylvics-dashboard
sylvics-up: "[[0. Establishments Masterpage]]"
sylvics-fullscreen: true
Review: '*Fictional place.* A plain stone church on Old Quay, older than anything round it, with a free recital at ten past one every Friday. It was the sailors'' church once: there are ship models hanging in the nave and a board of names by the door.


  I am not here for the church part, and nobody has ever asked. Friday is a home day and Old Quay is a short tram ride, so about once a month I eat early and sit in the fourth row on the left for forty minutes of whoever is playing. Students, mostly, and now and then somebody startlingly good. No programme notes, no interval, a plate by the door.


  In October a student cellist played the first of the [[🎵 Cello Suites]], and the building did something to the prelude that my kitchen speaker does not. **I booked the November concert on the tram home**: [[🎫 Cello suites at Depot 9]], at [[🪩 Depot 9]]. The hall was better played and worse heard. Stone wins.


  **Tips for next time**


  - Cold from October. Coat on, the whole time.

  - Left side, away from the door, or every latecomer becomes part of the music.

  - The September pianist played Satie, and I went home and put on [[🎵 Gymnopédies]] to check. Mine is slower.'
Dashboard_Prefix: CULTURE
Dashboard_Prefix_Color: "#f2d16a"
syl-icon: ⛪
Resources_Urls: []
created: 2025-01-31
updated: 2025-11-28
demo: true
Favorite: true
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Establishments - Culture.png
Upcoming_Events: []
---

```sylvics-view
EntityDashboardHero
```
