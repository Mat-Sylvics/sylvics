---
type: outdoors
Status: "Regular"
Type: Hill
Activity: Walking
Location: '[[🏙️ Port Vellan|Port Vellan]], Castle Mound'
Price: Free
Rating: "5"
Trails:
- name: Zigzag path from the south gate
  difficulty: Easy
  length: 1.2 km up
- name: The steep path, north side
  difficulty: Moderate, muddy from October
  length: 600 m, steep
- name: Rim walk around the keep
  difficulty: Easy
  length: 500 m
- name: Door to door from Lindgate Street
  difficulty: Easy
  length: 'About 6 km, the round trip: twenty minutes on foot from Fennick'
Session_Logs:
- date: 2025-04-27
  cost: 0
  text: With Ruth and Jonas. She beat us up the steep side, was gracious about it, and then asked who was responsible for the notice board.
- date: 2025-01-12
  cost: 0
  text: First Sunday up this year. Cold enough to count the ships and go home.
Companions:
  - "[[Jonas Reuter]]"
Resources:
- '[[🪷 The view from above]]'
- '[[⚓ See it from the hill]]'
Related_Files: []
Header_Schema:
- color: '#10b981'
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
  - National Park
  - City Park
  - Forest
  - Beach
  - Mountain
  - Lake
  - Trail
  - Garden
  - Hill
  - River
  - Nature Reserve
  - Other
  formula: ''
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: 🥾
  label: Activity
  key: Activity
  type: select
  options:
  - Walking
  - Hiking
  - Camping
  - Swimming
  - Biking
  - Relaxing
  - Mixed
  formula: ''
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: 📍
  label: Location
  key: Location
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
  icon: 🥾
  label: TRAILS
  key: Trails
  type: sylvics_trails
  folder: ''
  options: []
  options2: []
  width: 50%
  hideZero: false
  allowCreate: true
- color: '#10b981'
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
sylvics-up: "[[0. Establishments Masterpage]]"
sylvics-fullscreen: true
Review: |-
  *Fictional place.* The hill in the middle of [[🏙️ Port Vellan]], which lends its name to the streets around it. Ninety metres high, grass and gorse, a zigzag path, and on top what is left of [[🏛️ The Keep on Castle Mound]]: three walls and an opinionated notice board.

  Calling it a mountain is generous. But it is the only place in the city where you can see **the whole machine at once**: the estuary, the container terminal on the south bank, the cranes moving, a ship being worked. From up there the port looks like a diagram of itself. I have stood at the rail with a flask more times than I can count and worked out which berth was behind schedule.

  It is a Sunday place, and mostly a [[Jonas Reuter]] place. We walk up after his long breakfast and before he starts cooking. He looks at the keep and I look at the docks, and we each think the other is facing the wrong way.

  **Three times up in 2025 that I would keep:**

  - **9 March**, alone, two days before the launch. Marcus Aurelius recommends looking at human affairs from above, and I decided to try it literally. From the top, Quay House is a grey box the size of a fingernail. It helped for about four hours.
  - **27 April**, with Jonas and his mother Ruth Reuter, who took the steep path on purpose and was at the top first.
  - **7 September**, at night, for [[🗞️ Total lunar eclipse on 7 September 2025]]. Jonas, a blanket, a flask, about forty strangers and a dog. The moon came up already red over the terminal lights and nobody said anything for a while.
Dashboard_Prefix: OUTDOORS
Dashboard_Prefix_Color: "#6fd5b3"
syl-icon: 🏰
Resources_Urls: []
created: 2025-01-12
updated: 2025-09-07
demo: true
Favorite: true
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Establishments - Outdoors.png
Upcoming_Events: []
---

```sylvics-view
EntityDashboardHero
```
