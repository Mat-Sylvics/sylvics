---
type: venue
Status: Visited
Type: Games Café
Vibe: Loud
Price: 1
Rating: "3"
Neighborhood: '[[🏙️ Port Vellan|Port Vellan]], University Quarter'
Signature_Drinks:
- dish: Bottomless pot of tea
  price: 4
  rating: 4
- dish: Table fee, per person
  price: 5
- dish: Cheese toastie
  price: 6
  rating: 3
Upcoming_Events:
  - text: Go back and beat the café's copy on neutral ground
    completed: false
  - text: A wet Sunday with Jonas and the two-player train game he keeps mentioning
    completed: false
Session_Logs:
  - date: 2024-10-18
    cost: 9
    text: The café's copy of the co-operative game, four of us. Lost in fifty minutes. Theo checked the rule book. We had lost correctly.
Companions:
  - "[[Theo Lindqvist]]"
  - "[[Jonas Reuter]]"
Resources: []
Related_Files: []
Header_Schema:
- color: '#06b6d4'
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
  - Club
  - Bar
  - Lounge
  - Concert Hall
  - Pub
  - Dive Bar
  - Games Café
  - Workshop
  - Market
  - On the Water
  - Sauna
  - Open Evening
  - Other
  formula: ''
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: ✨
  label: Vibe
  key: Vibe
  type: select
  options:
  - Energetic
  - Chill
  - Intimate
  - Loud
  - Divey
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
- color: '#06b6d4'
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
- color: '#06b6d4'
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
- color: '#06b6d4'
  icon: 🗓️
  label: NEXT TIME
  key: Upcoming_Events
  type: sylvics_upcoming_events
  folder: ''
  options: []
  options2: []
  width: 50%
  hideZero: false
  allowCreate: true
  itemName: PLAN
  itemNames: plans
  hideProgress: true
  hideDone: true
  noStretch: true
  slimEmpty: true
- color: '#06b6d4'
  icon: 🍸
  label: AT THE COUNTER
  key: Signature_Drinks
  type: sylvics_menu_tracker
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#06b6d4'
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
- color: '#06b6d4'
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
- color: '#06b6d4'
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
- color: '#06b6d4'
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
- color: '#06b6d4'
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
- color: '#06b6d4'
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
- color: '#06b6d4'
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
- color: '#06b6d4'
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
- color: '#06b6d4'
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
Dashboard_Header_Color: "#06b6d4"
Strip_Emojis: true
Inherit_Blueprint: ""
cssclasses:
  - sylvics-dashboard
sylvics-up: "[[0. Establishments Masterpage]]"
sylvics-fullscreen: true
Dashboard_Prefix: ACTIVITY
Dashboard_Prefix_Color: "#69d3e5"
syl-icon: 🎲
Review: |-
  *Fictional place.* A board-game café in the University Quarter: four hundred boxes on warehouse shelving, a table fee, bottomless tea, and students explaining rules to one another at volume.

  This is where it started. In the autumn of 2024 [[Theo Lindqvist]] brought the four of us here and pulled down the café's copy of a co-operative game that the staff described as *hard but fair*. We lost in fifty minutes. Theo, who is competitive at games and nowhere else, asked to see the rule book to check that we had lost correctly. We had.

  A copy appeared that Christmas, and the losing moved to Harrow Hill: [[🎒 The co-operative game nobody has won]], nine attempts this year and nine defeats, logged in [[🪁 Board games]] and on the score sheets Theo keeps. **The café's copy is still the only one we have lost to in public.**

  I have not been back in 2025. First Fridays happen at [[🏡 Theo and Marisol's house]], where the tea is worse and nobody charges for the table.

  - Good for a wet afternoon with [[Jonas Reuter]] and something made for two.
  - Bad for conversation. The room is all hard surfaces and dice.

  **Our record here:** played 1, lost 1.
Resources_Urls: []
created: 2025-01-04
updated: 2025-12-06
demo: true
Favorite: false
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Establishments - Activities Quay.png
---

```sylvics-view
EntityDashboardHero
```
