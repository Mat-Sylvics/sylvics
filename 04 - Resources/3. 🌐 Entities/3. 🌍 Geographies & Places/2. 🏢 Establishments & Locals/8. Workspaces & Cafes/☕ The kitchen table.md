---
type: workspace
Status: "Regular"
Type: Home
Wifi: Decent
Outlets: Sparse
Noise_Level: Quiet
Price: Free
Rating: "5"
Location: '[[🏡 Flat on Lindgate Street|Home]], the kitchen'
Amenities:
  - name: Chair
    status: The one with its back to the window
  - name: Socket
    status: One, behind the bread bin
  - name: Light
    status: Dark until March; the pendant on its lowest setting
  - name: Company
    status: Pallet, on the next chair, pretending to sleep
  - name: Hazards
    status: Tracing paper, marmalade
Signature_Dishes:
  - dish: First coffee, moka pot
    price: 0
    rating: 5
  - dish: Soft eggs on rye, afterwards and only afterwards
    price: 0
    rating: 5
Session_Logs:
  - date: 2025-12-30
    cost: 0
    text: Last ordinary morning of the year at 06:45. Stopped mid-sentence, on purpose.
  - date: 2025-01-01
    cost: 0
    text: Wrote the identity statement for the year here, before anyone else was up.
Companions:
  - "[[Jonas Reuter]]"
Resources: []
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
  - Now and then
  - Seldom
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
  - Cafe
  - Coworking
  - Library
  - Hotel Lobby
  - Office
  - Home
  - Classroom
  - Client Room
  - On the Move
  - Other
  formula: ''
  folder: ''
  hideZero: false
  subFormula: 'const w = p.Wifi, o = p.Outlets, n = p.Noise_Level; const v = [w ? ''📶 '' + (w === ''None'' ? ''No wifi'' : w + '' wifi'') : '''', o ? ''🔌 '' + (o === ''None'' ? ''No sockets'' : o + '' sockets'') : '''', n ? ''🔊 '' + (n === ''Medium'' ? ''Medium noise'' : n) : ''''].filter(Boolean); return v.length ? v.join('' · '') : ''<span style="opacity:.45;">Wifi, sockets, noise</span>'';'
  subTitle: Working conditions
  subFields:
  - key: Wifi
    label: Wifi
    type: select
    options:
    - Fast
    - Decent
    - Slow
    - None
  - key: Outlets
    label: Sockets
    type: select
    options:
    - Abundant
    - Sparse
    - None
  - key: Noise_Level
    label: Noise
    type: select
    options:
    - Quiet
    - Medium
    - Loud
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
  icon: ☕
  label: ON THE TABLE
  key: Signature_Dishes
  type: sylvics_menu_tracker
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
  icon: 🛎️
  label: AMENITIES
  key: Amenities
  type: sylvics_amenities
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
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
  *Fictional.* A round oak table that came with Jonas, seats four, wobbles on the leg nearest the window.

  **06:45, before anybody is awake to object.** This is where [[🔹 Write 300 words]] happens on ordinary days: after the walk, before the tram, with the first coffee and one piece of music. I put on the aria of the [[🎵 Goldberg Variations]] and start typing when it starts. By the time the first variations are under way I have a paragraph, and I stop at about 300 words or at 07:45, whichever comes first. Mid-sentence is fine. It makes tomorrow easier.

  No lyrics. No inbox. The laptop faces the wall, not the window.

  In the evenings it is Jonas's table. He draws on tracing paper here, to scale, with the roll held down by the pepper mill, and I have learned to check for drawings before I put a pan down.

  It is also where I abandoned notes system number four, in November 2024, having told nobody it existed. I prefer what the table is used for now.
Dashboard_Prefix: WORKSPACE
Dashboard_Prefix_Color: "#6fd5b3"
syl-icon: 🕯️
Resources_Urls: []
created: 2025-01-05
updated: 2025-12-30
demo: true
Favorite: true
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Establishments - Workspaces.png
Upcoming_Events: []
---

```sylvics-view
EntityDashboardHero
```
