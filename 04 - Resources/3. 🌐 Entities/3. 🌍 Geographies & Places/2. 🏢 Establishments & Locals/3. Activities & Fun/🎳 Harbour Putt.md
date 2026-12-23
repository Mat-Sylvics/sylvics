---
type: activity
Status: Visited
Type: Mini Golf
Vibe: Competitive
Neighborhood: '[[🏙️ Port Vellan|Port Vellan]], Old Quay'
Price: 1
Rating: "4"
Highlights:
  - highlight: Hole 14, the crane
    notes: Let the arm pass twice and play on the third
  - highlight: Go before five
    notes: After that it is all stag parties
  - highlight: April to October only
    notes: We missed the whole of 2025
  - highlight: Theo's receipt
    notes: The running total goes back to 2023 and lives in his wallet
Session_Logs:
  - date: 2023-08-13
    cost: 6
    text: First time. Theo won by eleven and kept the scorecard.
  - date: 2024-06-09
    cost: 6
    text: Jonas led until the lock gate. Theo won.
  - date: 2024-10-06
    cost: 6
    text: Last weekend of the season, in coats. I beat Jonas for the first time, by one.
Companions:
- '[[Theo Lindqvist]]'
- '[[Jonas Reuter]]'
- '[[Marisol Pérez]]'
Resources:
  - "[[🚉 Old Quay ferry landing]]"
  - "[[🍽️ The Herring House]]"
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
  - Bowling
  - Arcade
  - Escape Room
  - Go-Kart
  - Mini Golf
  - Laser Tag
  - Trampoline Park
  - Theme Park
  - Water Park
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
  - Retro
  - Modern
  - Family-Friendly
  - Competitive
  - Chill
  - Energetic
  - Adventurous
  - Loud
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
Review: '*Fictional. Eighteen holes of mini-golf on the old fish quay, open April to October.*


  Every hole is a piece of the port in painted concrete: a lighthouse, a lock gate that opens and shuts, a container crane whose arm sweeps the ball into the water if your timing is off.


  It is taken **more seriously than it deserves**. [[Theo Lindqvist]] is competitive at games and nowhere else, and here he becomes a different man: he reads the slope, he walks the hole. [[Jonas Reuter]] draws the angles in the air with one finger and then misses. [[Marisol Pérez|Marisol]] and I play for second-to-last.


  There is a running total on the back of a receipt in Theo''s wallet. It goes back to 2023.


  **Tips for next time**


  - Hole 14, the crane: wait for the arm to pass **twice** and play on the third.

  - Go before five. After that it is all stag parties.

  - 2025 passed without a round. Theo says the title therefore stays with him, and he has a point.'
Dashboard_Prefix: ACTIVITY
Dashboard_Prefix_Color: "#69d3e5"
syl-icon: ⛳
Resources_Urls: []
created: 2025-01-18
updated: 2025-10-12
demo: true
Favorite: false
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Establishments - Activities Quay.png
Upcoming_Events: []
---

```sylvics-view
EntityDashboardHero
```
