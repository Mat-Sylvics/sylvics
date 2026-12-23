---
type: workspace
Status: Now and then
Type: Office
Wifi: Fast
Outlets: Abundant
Noise_Level: Loud
Price: Free
Rating: "3"
Location: '[[🏙️ Port Vellan|Port Vellan]], Greywater Docks, third floor'
Amenities:
  - name: My desk
    status: Third floor, river side, fourth from the pillar
  - name: Second monitor
    status: Yes, and a chair I have adjusted exactly once
  - name: Small room by the stairs
    status: Bookable, seats two, no window, perfect
  - name: Canteen
    status: Top floor, under the glass roof
  - name: Gym
    status: Basement, behind a door marked Plant
  - name: Bike store
    status: Ground floor, with the one shower
  - name: View
    status: Four cranes and whatever is alongside
Signature_Dishes:
  - dish: Soup upstairs
    price: 4.2
    rating: 5
  - dish: Coffee from the third-floor machine
    price: 0
    rating: 2
  - dish: Biscuits somebody brought back from a customer
    price: 0
    rating: 3
Session_Logs:
  - date: 2025-05-12
    cost: 0
    text: New structure in effect. One team, two backlogs, Priya's desk empty.
  - date: 2025-03-12
    cost: 0
    text: 02:40. Priya proposed rolling back auto-triage and I agreed in four minutes.
  - date: 2025-03-11
    cost: 0
    text: Launch night. Cold pizza on Priya's desk, dashboards until late.
  - date: 2025-02-12
    cost: 0
    text: Go or no-go in the glass room on four. I said no.
Companions:
- '[[Priya Raman]]'
- '[[Callum Reid]]'
Resources:
- '[[🗞️ Tram line 4 extension opens to Marsh End]]'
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
  *Fictional.* The head office of [[🏢 Halden Freight Systems]] in Greywater Docks: six floors of brick and glass on the south bank, a former shipping agent's building with the old company name still in the stone over the door.

  My desk is on the **third floor, facing the cranes**. I chose it for that. On a slow afternoon I can watch a ship being unloaded and count how long a box hangs in the air, which is a form of customer research.

  It is an open-plan floor and behaves like one. Tuesday and Wednesday are workable. Thursday, when everybody is in, is a wall of sound, and I book the small room by the stairs or leave for lunch on Old Quay.

  This is the building where [[📂 Exceptions Inbox general availability]] happened: the go or no-go on 12 February in the glass room on four, the launch night on 11 March with cold pizza on Priya's desk, and the rollback at 02:40 with five of us and the cleaners.

  Three stars as a place to think. Five as a place to find out what is true.

  **How an office week goes**

  - **Tuesday.** Tram at 08:10. Stand-up, then the long meetings. Out at 17:00 sharp for the tray-bake and the lecture.
  - **Wednesday.** The quiet one. One-to-ones in the afternoon: Dov at 14:00 until June.
  - **Thursday.** Everybody. Katarina at 10:00 since July, lunch with Callum, and nothing that needs thought after 15:00.
  - **Monday and Friday.** Not here. Mornings protected since 20 January.

  Since the reorganisation in May the Exceptions and Tracking people sit together by the windows and Priya is two floors up. I notice it most on Tuesdays.

  On the loud days it is headphones and [[🎵 Moss and Stone]], and the floor goes away.
Dashboard_Prefix: WORKSPACE
Dashboard_Prefix_Color: "#6fd5b3"
syl-icon: 🏢
Resources_Urls: []
created: 2025-01-07
updated: 2025-09-11
demo: true
Favorite: false
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Establishments - Workspaces.png
Upcoming_Events: []
---

```sylvics-view
EntityDashboardHero
```
