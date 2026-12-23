---
type: sports
Status: Active Member
Type: Commercial Gym
Primary_Focus: Powerlifting
Location: '[[🏙️ Port Vellan|Port Vellan]], Tannery District'
Price: 2
Rating: "5"
Amenities:
  - name: Lifting platforms
    status: Six, each with its own bar
  - name: Mirrors
    status: None, on purpose
  - name: Showers
    status: Two, hot by 06:45
  - name: Lockers
    status: Bring a padlock
  - name: Kettlebells and sleds
    status: Back corner, enough for conditioning
  - name: Coffee
    status: A filter machine nobody admits to owning
Schedule:
  - class: Coached strength session
    instructor: Bram Keller
    time: Mon, Wed, Fri 07:00
  - class: Open gym
    instructor: No coach on the floor
    time: Daily from 06:30
  - class: Technique hour for new lifters
    instructor: Bram Keller
    time: Sat 10:00
  - class: Testing week
    instructor: Bram Keller
    time: Once a year, November
Session_Logs:
  - date: 2025-11-21
    cost: 0
    text: Deadlift 115. Jamila shouted, Bram wrote the date on the whiteboard.
  - date: 2025-11-19
    cost: 0
    text: Bench 50, a slow one.
  - date: 2025-11-17
    cost: 0
    text: Squat 85 on the first day of testing week.
  - date: 2025-09-01
    cost: 0
    text: Block three starts. New belt, same platform.
  - date: 2025-04-07
    cost: 0
    text: "Block two, rewritten around the finger: straps for deadlifts, no pull-ups."
  - date: 2025-01-06
    cost: 0
    text: Block one, day one. Squats felt honest.
Companions:
  - "[[Bram Keller]]"
  - "[[Caleb Ostrow]]"
Resources:
- '[[♦️ Barbell technique]]'
- '[[🕰️ The first pull-up]]'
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
Review: |-
  *Fictional place.* A former dye works in the Tannery District of [[🏙️ Port Vellan]] with **six platforms, no mirrors** and a whiteboard that matters more than any app. It opens at 06:30, which is the only reason a 07:00 session is possible before the tram.

  [[Bram Keller]] coaches here and writes every programme in pencil. All of [[📂 Three strength blocks]] happened on platform four: the base block, the block rewritten around a taped finger, and the one that ended in [[🏋️ Testing week]]. Jamila Okafor lifts on platform five at the same hour and shouts at the right moments.

  - No music before 08:00 unless somebody asks, and nobody asks.
  - Chalk is in a bucket by the door. The bucket is always full, which I have never seen anyone arrange.
  - The whiteboard keeps first times: my first pull-up is still up there from November 2023, slightly smudged.

  > [!note] What it costs
  > The membership is [[💳 Barbell gym membership]]; coaching is paid separately on the same day. I have stopped asking whether it is worth it. The answer is in the squat.

  **Tips for next time**

  - Arrive at 06:50, not 07:00. The warm-up is not optional and Bram can tell.
  - **Leave one in the tank.** He means it, and the weeks I ignored it are visible in the log.
  - Monday whether or not Monday deserves it.
  - The radiator by platform four works. The one by platform six is decorative.
Dashboard_Prefix: SPORTS VENUE
Dashboard_Prefix_Color: "#6fd5b3"
syl-icon: 🏋️
Resources_Urls: []
created: 2025-01-05
updated: 2025-11-22
demo: true
Favorite: false
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Establishments - Sports.png
Upcoming_Events: []
---

```sylvics-view
EntityDashboardHero
```
