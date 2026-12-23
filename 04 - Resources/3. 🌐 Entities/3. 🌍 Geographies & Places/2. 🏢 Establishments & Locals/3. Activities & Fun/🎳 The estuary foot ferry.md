---
type: activity
Status: "Regular"
Type: On the Water
Vibe: Chill
Neighborhood: '[[🏙️ Port Vellan|Port Vellan]], Old Quay to the south bank'
Price: 1
Rating: "5"
Highlights:
  - highlight: Twelve minutes each way
    notes: Every twenty minutes; Sunday's last boat back is earlier
  - highlight: Card only
    notes: The cash tin went in 2024
  - highlight: Downstream rail
    notes: Terminal and cranes; upstream is the bridge and the lido
  - highlight: The city in one line
    notes: Keep, market roof and Quay House from mid-channel
Session_Logs:
  - date: 2024-11-17
    cost: 3
    text: Grey, flat water. Counted eleven ships at anchor. Jonas forgot his gloves and had my left one.
  - date: 2025-02-16
    cost: 3
    text: After the worst week of the month. Did not talk much. Went across twice.
  - date: 2025-08-10
    cost: 3
    text: Warm evening crossing with the binoculars. Two cormorants on the channel marker, one container ship being turned by tugs.
Companions:
  - "[[Jonas Reuter]]"
Resources:
- '[[🪁 Birdwatching on the estuary]]'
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
Review: |-
  *Fictional, like the river it crosses.*

  A flat green boat that takes **twelve minutes** to cross the [[🏞️ Vell Estuary]] from [[🚉 Old Quay ferry landing]] and twelve to come back. It is public transport for the people who work on the south bank and an outing for everyone else. A return costs less than a coffee, and unlike the coffee it comes with cranes.

  [[Jonas Reuter]] and I do it on Sundays when neither of us can decide what to do. We stand at the rail on the downstream side. He looks at the bridge and I look at the terminal, and we each explain to the other what is wrong with it.

  From the middle of the channel you can see the whole city in one line: the keep on its hill, the market roof, Quay House where I work. It is the cheapest way I know to feel that the week was small.

  **Return fare:** 3 euros.

  **Tips for next time**

  - Every twenty minutes; the last crossing back is earlier on Sundays, so check the board at the pontoon.
  - **Card only.** The cash tin went in 2024.
  - Downstream rail for the terminal, upstream rail for the bridge and the lido.
  - Do not get off on the south bank expecting anything. There is a bus shelter and a very good view of where you came from.
Dashboard_Prefix: ACTIVITY
Dashboard_Prefix_Color: "#69d3e5"
syl-icon: ⛴
Resources_Urls: []
created: 2025-01-18
updated: 2025-08-10
demo: true
Favorite: true
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Establishments - Activities Quay.png
Upcoming_Events: []
---

```sylvics-view
EntityDashboardHero
```
