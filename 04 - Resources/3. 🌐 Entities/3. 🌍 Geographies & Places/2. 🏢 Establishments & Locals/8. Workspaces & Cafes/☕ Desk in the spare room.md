---
type: workspace
Status: Regular
Type: Home
Wifi: Fast
Outlets: Abundant
Noise_Level: Quiet
Price: Free
Rating: "3"
Location: "[[🏡 Flat on Lindgate Street|Home]], the second bedroom"
Amenities:
  - name: Desk
    status: Sits and stands; two heights saved, mine and wrong
  - name: Monitor
    status: One, on an arm
  - name: Cable tray
    status: The second one. The first was the wrong width for three weeks
  - name: Shelving
    status: Full already
  - name: Window shelf
    status: Occupied
  - name: Door
    status: Closes
Signature_Dishes:
  - dish: Coffee number two, from the moka pot
    price: 0
    rating: 4
  - dish: Rye toast eaten standing at the up setting
    price: 0
    rating: 4
  - dish: Water glass Pallet drinks from when I look away
    price: 0
    rating: 3
Session_Logs:
  - date: 2025-10-06
    cost: 0
    text: The old laptop died at this desk mid-sentence. New one bought the same day.
  - date: 2025-09-26
    cost: 0
    text: Promotion case finished here and sent at 16:10. Then I closed the door from the outside.
  - date: 2025-06-14
    cost: 0
    text: Lamp fitted. Called it finished. First full working day on the Monday.
Companions:
  - "[[Jonas Reuter]]"
Resources:
  - "[[🦾 Stiff neck reset]]"
  - "[[Office monitor, chair and lamp settings]]"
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
  - color: "#10b981"
    icon: 📋
    label: Overview
    key: ""
    type: tab_marker
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#10b981"
    icon: 📝
    label: MY TAKE
    key: Review
    type: textarea
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
    autoHeight: true
  - color: "#10b981"
    icon: ☕
    label: ON THE TABLE
    key: Signature_Dishes
    type: sylvics_menu_tracker
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#10b981"
    icon: 🗓️
    label: NEXT TIME
    key: Upcoming_Events
    type: sylvics_upcoming_events
    folder: ""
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
  - color: "#10b981"
    icon: 🧾
    label: Details
    key: ""
    type: tab_marker
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#10b981"
    icon: 🛎️
    label: AMENITIES
    key: Amenities
    type: sylvics_amenities
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#10b981"
    icon: 🗓️
    label: Log
    key: ""
    type: tab_marker
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#10b981"
    icon: 🗒️
    label: VISITS
    key: Session_Logs
    type: maintenance_log
    folder: ""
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
  - color: "#10b981"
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
  - color: "#10b981"
    icon: 📓
    label: IN THE JOURNAL
    key: ""
    type: journal_mentions
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    hideEmpty: true
  - color: "#10b981"
    icon: 🔗
    label: Links
    key: ""
    type: tab_marker
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#10b981"
    icon: 📚
    label: RESOURCES
    key: Resources
    type: resource_grid
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
    fill: true
    noStretch: true
  - color: "#10b981"
    icon: 🔗
    label: LINKED FROM
    key: ""
    type: linked_from
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
    hideEmpty: true
    fill: true
    groupByKind: true
  - color: "#10b981"
    icon: ⏹️
    label: END OF TABS
    key: ""
    type: end_tabs
    folder: ""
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
  *Fictional, like the flat around it.*

  The home office, finished on **14 June 2025**, three months after it started and 142 euros over budget. Before that this room was a box store with a door we kept shut. The whole saga is in [[🛠️ Home office in the spare room]].

  What is in it: the [[📦 Height-adjustable desk]], second-hand, carried up three floors on 5 April by Theo, Jonas and me in that order of usefulness. A wall of shelving. A lamp. A window shelf Jonas built for Pallet, which she ignored for a month and has not left since.

  **What works**

  - Monday and Friday mornings in here with the door closed are the best working hours of my week.
  - Standing after lunch. I did not expect to use the up button and I use it daily.
  - A door. I had forgotten what a door does.

  **What the afternoon light does**

  The window faces west over the yard. From about 15:30 between April and September the sun comes in low across the desk and turns the screen into a mirror. I can see my own face, the shelving behind me and no spreadsheet. The blind fixes the screen and makes the room a cave. So far I have settled it by turning the desk a quarter and by doing calls, not documents, after three.

  Pallet has decided the desk is hers. I work around the edge.

  **Tips for next time**

  Not for next time, for next summer:

  1. **Deal with the west light properly.** A translucent blind, not a blackout one.
  2. A second chair, so that Jonas stops sitting on the desk.
  3. Do not add anything else. The room is finished. That is the rule for the vault and it can be the rule for the room.

  What plays in here is [[🎵 Forest Floor]], through headphones, or nothing.
Dashboard_Prefix: WORKSPACE
Dashboard_Prefix_Color: "#6fd5b3"
syl-icon: 🪴
Resources_Urls: []
created: 2025-06-14
updated: 2025-11-02
demo: true
Favorite: true
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Establishments - Workspaces.png
Upcoming_Events: []
---

```sylvics-view
EntityDashboardHero
```
