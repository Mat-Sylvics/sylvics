---
type: workspace
Status: Seldom
Type: Client Room
Wifi: Fast
Outlets: Abundant
Noise_Level: Medium
Price: Free
Rating: "5"
Location: '[[🏙️ Port Vellan|Port Vellan]], Tannery District, first floor of the studio'
Amenities:
  - name: Whiteboard wall
    status: Eight metres, floor to ceiling
  - name: Tables
    status: Movable, set in threes on request
  - name: Projector
    status: Works first time, both times
  - name: Pens
    status: Tested by Arvid beforehand
  - name: Windows
    status: North light, no glare
  - name: Kitchen
    status: Next door, proper cups
Signature_Dishes:
  - dish: Studio filter coffee
    price: 0
    rating: 4
  - dish: Cinnamon knots from the bakery downstairs
    price: 0
    rating: 5
  - dish: Lunch with Leona afterwards, her treat
    price: 0
    rating: 5
Session_Logs:
  - date: 2025-11-21
    cost: 0
    text: Metrics workshop. The interval exercise landed; the one on priors needed ten more minutes.
  - date: 2025-04-11
    cost: 0
    text: Pricing workshop, ten people. Leona took me to lunch after and asked what I would charge next time.
Companions:
  - "[[Leona Abara]]"
Resources:
- '[[🤝 Brightwater Studio - pricing workshop]]'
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
  *Fictional.* The long room on the first floor of [[🏢 Brightwater Studio]], a converted tannery workshop with iron columns down the middle and one entire wall painted as a whiteboard.

  I have worked in it exactly twice and been paid both times, which makes it the most profitable room I know.

  - **11 April.** The half-day pricing workshop: three exercises, one case, ten people. Prepared over five evenings in [[📂 Pricing workshop for Brightwater Studio]]. The whiteboard wall took the whole pricing case at once, left to right, and nobody had to remember anything.
  - **21 November.** The metrics and uncertainty workshop, in the afternoon. I had deadlifted 115 kg at seven that morning and arrived with chalk on my trousers.

  Leona sits at the back for the first twenty minutes and then leaves, which I have decided is a compliment. Arvid Lund, who runs operations, has the room set before I arrive: pens that work, tables in threes, the projector already warm.

  A room that makes ten people talk to each other instead of to me.
Dashboard_Prefix: WORKSPACE
Dashboard_Prefix_Color: "#6fd5b3"
syl-icon: 🖍️
Resources_Urls: []
created: 2025-04-11
updated: 2025-11-22
demo: true
Favorite: false
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Establishments - Workspaces.png
Upcoming_Events: []
---

```sylvics-view
EntityDashboardHero
```
