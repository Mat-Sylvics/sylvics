---
type: sports
Status: Former Member
Type: Private Studio
Primary_Focus: Yoga
Location: '[[🏙️ Port Vellan|Port Vellan]], Fennick'
Price: 2
Rating: "3"
Amenities:
  - name: Studio
    status: One room, twelve mats at most
  - name: Mats and blocks
    status: Provided
  - name: Blankets
    status: Wool, slightly scratchy
  - name: Changing
    status: A screen in the corner
  - name: Tea
    status: Herbal, afterwards, on a tray
Schedule:
  - class: Slow flow
    instructor: Studio teacher
    time: Mon and Thu 18:30
  - class: Mobility for desk workers
    instructor: Studio teacher
    time: Wed 12:30
  - class: Restorative
    instructor: Studio teacher
    time: Sun 17:00
Session_Logs:
  - date: 2024-11-17
    cost: 0
    text: "Tenth and last class on the card: the Sunday restorative. Fourteen months after the first."
  - date: 2023-09-18
    cost: 120
    text: Bought the ten-class card and took the Monday slow flow. Full of intentions.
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
Review: '*Fictional place.* A first-floor yoga studio in Fennick above a shop that sells lampshades: pale floorboards, a rail of blankets, a teacher with a very quiet voice. I bought **a ten-class card and it lasted me fourteen months**, which tells you everything a review could.


  Nothing is wrong with it. The classes are careful and unhurried, and nobody has ever tried to sell me anything. The problem is that a seventy-five-minute class needs an evening, and my evenings were already spoken for.


  **Why i stopped, and what i kept**


  What I kept is smaller and better than the class. The hip and thoracic sequence became [[🏋️ Ten-minute mobility]], done on the living-room floor with the cat in the way. The lying-still part at the end, which I was bad at, turned into [[🪷 Body scan for bad nights]], which I am only slightly less bad at.


  I would go back for the Sunday class in a month with nothing in it. *There has not been one yet.*'
Dashboard_Prefix: SPORTS VENUE
Dashboard_Prefix_Color: "#6fd5b3"
syl-icon: 🧘
Resources_Urls: []
created: 2025-01-12
updated: 2025-08-24
demo: true
Favorite: false
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Establishments - Sports.png
Upcoming_Events: []
---

```sylvics-view
EntityDashboardHero
```
