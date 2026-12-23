---
type: sports
Status: Visited
Type: Climbing Gym
Primary_Focus: Bouldering
Location: '[[🏙️ Brannock|Brannock]], near the canal'
Price: 2
Rating: "4"
Amenities:
  - name: Main overhang
    status: Steep, long, humbling
  - name: Slab room
    status: Small, quiet, at the back
  - name: Rope wall
    status: Yes, not for me yet
  - name: Café
    status: Proper coffee, Ines approves
  - name: Shoe hire
    status: Available, not recommended
Schedule:
  - class: Reset
    instructor: Setting team
    time: Fortnightly, midweek
  - class: Social climb
    instructor: Open to all
    time: Fri from 18:00
  - class: Beginners' rope course
    instructor: House instructors
    time: Weekends, booked ahead
Session_Logs:
  - date: 2024-10-19
    cost: 12
    text: Day pass with Mateo. Two problems on the slab, none on the overhang.
  - date: 2024-03-23
    cost: 12
    text: First visit. Ines lasted forty minutes and said so.
Companions:
  - "[[Mateo Varga]]"
  - "[[Ines Castellan]]"
Resources:
  - "[[🏡 Ines and Mateo's flat]]"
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
Review: '*Fictional place.* A climbing wall in Brannock, in an old grain store by the canal, where [[Mateo Varga]] takes me when I visit. It is bigger and steeper than Chalkline and the name is not a joke: the main wall leans over you from the first hold.


  Mateo climbs the way he does everything, patiently, and spots me as if I were a patient. [[Ines Castellan]] comes when her rota allows, climbs for forty minutes in borrowed shoes, announces that she has done enough exercise for the quarter, and goes to find the coffee.


  **Tips for next time**


  - Their grades feel half a step harder than at home. Mateo says it is the other way round.

  - The slab in the back room is the only wall here I would call friendly.

  - **Bring my own shoes.** The hire pairs have had a hard life.'
Dashboard_Prefix: SPORTS VENUE
Dashboard_Prefix_Color: "#6fd5b3"
syl-icon: 🧗
Resources_Urls: []
created: 2025-01-19
updated: 2025-08-18
demo: true
Favorite: false
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Establishments - Sports.png
Upcoming_Events: []
---

```sylvics-view
EntityDashboardHero
```
