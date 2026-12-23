---
type: sports
Status: Visited
Type: Swimming Pool
Primary_Focus: Lane swimming
Location: '[[🏙️ Port Vellan|Port Vellan]], Northbank'
Price: 1
Rating: "3"
Amenities:
  - name: Main pool
    status: 25 metres, six lanes, warm
  - name: Teaching pool
    status: Busy on Saturday mornings
  - name: Lockers
    status: Wristband
  - name: Showers
    status: Hot, plentiful
  - name: Hairdryers
    status: Four, all working
  - name: Café
    status: Vending machine only
Schedule:
  - class: Lane swimming
    instructor: Lifeguards only
    time: Weekdays 06:30 to 08:30, Sun 17:00 to 19:00
  - class: Children's lessons
    instructor: Pool teachers
    time: Sat 09:00 to 12:00
  - class: Aqua fit
    instructor: Pool instructor
    time: Tue and Thu 10:00
Session_Logs:
  - date: 2025-11-30
    cost: 5.5
    text: Thirty lengths of the short pool on a wet Sunday.
  - date: 2025-11-02
    cost: 5.5
    text: Back in the water after the cold. Slow lane, no shame.
  - date: 2025-09-28
    cost: 5.5
    text: First indoor swim. Missed the cranes.
Companions: []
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
  - Active Member
  - Former Member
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
  - Commercial Gym
  - Private Studio
  - Climbing Gym
  - Martial Arts Dojo
  - Swimming Pool
  - Sports Club
  - Track & Field
  - Leisure Centre
  - Outdoor Gym
  - Workplace Gym
  - Other
  formula: ''
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: 🎯
  label: Focus
  key: Primary_Focus
  type: select
  options:
  - Powerlifting
  - Bodybuilding
  - CrossFit
  - Yoga
  - Pilates
  - Bouldering
  - Swimming
  - Open water
  - Lane swimming
  - Calisthenics
  - Squash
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
  icon: 🤸
  label: TIMETABLE
  key: Schedule
  type: sylvics_schedule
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
Review: '*Fictional place.* The indoor 25-metre pool two streets back from the river, and the place that takes over when [[🏋️ Estuary Lido]] locks its gate in September. It is warm, tiled, chlorinated and perfectly adequate, and I resent it slightly for all four reasons.


  What is left of [[🪁 Lido swimming]] between October and April happens here, which is to say **not much**: a length is half as long and the ceiling is where the sky should be. But a swim on a wet Sunday in November still does what a swim does.


  **Tips for next time**


  - The slow lane is honest about being slow.

  - Sunday after 17:00 is quiet. Saturday morning is children''s lessons and should be avoided.

  - The hairdryers work, which matters more in November than it sounds.'
Dashboard_Prefix: SPORTS VENUE
Dashboard_Prefix_Color: "#6fd5b3"
syl-icon: 🏊
Resources_Urls: []
created: 2025-01-12
updated: 2025-11-30
demo: true
Favorite: false
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Establishments - Sports.png
Upcoming_Events: []
---

```sylvics-view
EntityDashboardHero
```
