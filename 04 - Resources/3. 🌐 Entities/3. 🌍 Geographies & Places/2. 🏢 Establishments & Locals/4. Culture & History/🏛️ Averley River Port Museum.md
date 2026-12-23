---
type: culture
Status: Visited
Type: Museum
Focus: History
Neighborhood: '[[🏙️ Averley|Averley]], on the quay'
Price: 1
Rating: "4"
Exhibitions:
  - name: "Working the quay: tools and gauges"
    type: Permanent
    dates: Front room
  - name: The crews, 1950s to 2000s
    type: Permanent
    dates: Back room; the 1990s are on the left wall
  - name: A year on the river
    type: Temporary
    dates: Volunteers' choice, changes each spring
Session_Logs:
  - date: 2025-04-19
    cost: 3
    text: After the reading morning at the library. Twenty minutes meant, fifty spent. The volunteer knew his name.
  - date: 2023-08-12
    cost: 3
    text: With Ines. She found him in the photograph before I did.
  - date: 2019-11-02
    cost: 3
    text: First time back since March. Front room only.
Companions:
- '[[Ines Castellan]]'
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
Review: |-
  *Fictional place.* Two rooms in a former grain warehouse on the quay at [[🏙️ Averley]], run by volunteers, open at weekends and whenever someone has the key. One room is tools and one room is photographs.

  I go for one photograph. It is on the left wall of the second room, about the size of a paperback: a crew of nine in front of a crane, in what the label says is 1996. **My father is at the back, not looking at the camera.** He is looking at something above the frame, which will have been the jib. Tomas Castellan was a crane mechanic on this quay for most of his working life, and this is the only public trace of him that I know of.

  The rest of the museum is the quay of [[🕰️ Saturday mornings on the Averley quay]] put behind glass: a tally board, a brass gauge, a grease gun I recognise by its dent. It takes twenty minutes and I have never managed it in less than forty.

  - Our own pictures are in [[Quay photographs, scanned]].
  - What he wrote down after work is in [[🕰️ My father's repair notebooks]].
  - The crane he liked least stands on Old Quay in Port Vellan now: [[🏛️ Crane No. 4]].

  **Open:** weekends, 10:00 to 16:00.

  **Tips for next time**

  - Weekends only, and shut for lunch whenever the volunteer is hungry.
  - **Bring coins.** The donation box is a real box.
  - Ask before photographing the photograph. They say yes, and they like being asked.
  - Do not go on the way to the train. Go when there is an hour after it with nothing in it.
Dashboard_Prefix: CULTURE
Dashboard_Prefix_Color: "#f2d16a"
syl-icon: 📷
Resources_Urls: []
created: 2025-01-12
updated: 2025-04-21
demo: true
Favorite: false
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Establishments - Culture.png
Upcoming_Events: []
---

```sylvics-view
EntityDashboardHero
```
