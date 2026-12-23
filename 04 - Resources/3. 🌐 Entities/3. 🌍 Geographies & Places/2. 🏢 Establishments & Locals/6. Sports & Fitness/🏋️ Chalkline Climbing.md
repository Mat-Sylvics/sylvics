---
type: sports
Status: Active Member
Type: Climbing Gym
Primary_Focus: Bouldering
Location: '[[🏙️ Port Vellan|Port Vellan]], Marsh End'
Price: 2
Rating: "5"
Amenities:
  - name: Bouldering walls
    status: Slab, vertical, two overhangs and a cave
  - name: Training board
    status: Yes, and off limits to my left hand until autumn
  - name: Fingerboards
    status: Three, with a sign about warming up
  - name: Café counter
    status: Good flapjacks, coffee Caleb will not drink
  - name: Showers
    status: Two, queue after 13:00 on Saturdays
  - name: Shoe hire
    status: "Yes"
  - name: Resident dog
    status: Smear, asleep under the desk
Schedule:
  - class: Reset
    instructor: Dario Conti and the setting team
    time: One sector every Thursday
  - class: Technique for returners
    instructor: House coach
    time: Tue 18:30
  - class: Winter boulder league
    instructor: Dario Conti
    time: Monthly Friday evening, October to March
  - class: Outdoor intro evening
    instructor: Dario Conti
    time: Once each summer
Session_Logs:
- date: 2025-12-12
  cost: 0
  text: League night. Fourteenth of twenty-two and pleased. Hana flashed the one I fell off four times.
- date: 2025-12-06
  cost: 0
  text: First 6B. Caleb poured tea as if nothing had happened. Hana drew the left foot in chalk on the mat.
- date: 2025-08-16
  cost: 0
  text: Big holds again for the first time since March.
- date: 2025-07-30
  cost: 0
  text: 'Outdoor intro evening: knots, helmets, how sandstone behaves when wet.'
- date: 2025-03-29
  cost: 0
  text: Eclipse on the forecourt, then slabs.
- date: 2025-03-15
  cost: 0
  text: A pop in the left ring finger on a small yellow crimp. Stopped.
Companions:
  - "[[Caleb Ostrow]]"
  - "[[Hana Kobayashi]]"
Resources:
- '[[Chalkline circuit colours]]'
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
Review: '*Fictional place.* A bouldering wall in a former tram shed in Marsh End. The rails are still in the floor under the matting, and the roof is high enough that chalk hangs in the light like weather. Saturdays at about 11:00 since 2022, nearly always with [[Caleb Ostrow]], who climbs a grade harder than I do and brings a flask of tea to prove a point about my coffee.


  This is where [[🪁 Bouldering]] lives, and it is paid for by [[💳 Climbing wall membership]], which Nico Albrecht let me pause at half price while my finger was taped. Dario Conti sets the problems and names them after pasta shapes. The yellow crimp that did the damage on 15 March was on a problem called *orecchiette*.


  **What happened here in 2025**


  - 29 March: stood outside on the forecourt with half the wall, watching [[🗞️ Partial solar eclipse on 29 March 2025]] through Caleb''s school glasses.

  - April to August: slabs and open hands only. It taught me footwork, which I would not have chosen.

  - 30 July: [[📌 Go to the outdoor intro evening]], which turned into [[🎫 Sarn Ridge intro evening at Chalkline]]: knots, helmets, wet sandstone.

  - 6 December: the first 6B.

  - 12 December: [[🎫 Chalkline winter boulder league night]].


  Since the tram extension opened in March, line 4 runs from Fennick straight to the door. Watching people land badly on these mats is also the reason I signed up for [[⚡ First-aid refresher with Mateo''s group]].


  **Milestones on this wall**


  - *6 December 2025.* First Font 6B indoors

  - *12 September 2025.* Finger discharged; crimps allowed again

  - *15 March 2025.* A2 pulley strain on the yellow crimp

  - *8 October 2022.* Sprained an ankle in my first year. The mats are good; my landing was not.'
Dashboard_Prefix: SPORTS VENUE
Dashboard_Prefix_Color: "#6fd5b3"
syl-icon: 🧗
Resources_Urls: []
created: 2025-01-11
updated: 2025-12-13
demo: true
Favorite: false
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Establishments - Sports.png
Upcoming_Events: []
---

```sylvics-view
EntityDashboardHero
```
