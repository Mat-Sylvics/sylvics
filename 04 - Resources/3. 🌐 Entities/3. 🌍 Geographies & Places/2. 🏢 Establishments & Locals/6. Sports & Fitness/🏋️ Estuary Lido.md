---
type: sports
Status: "Regular"
Type: Swimming Pool
Primary_Focus: Open water
Location: '[[🏙️ Port Vellan|Port Vellan]], Northbank'
Price: 1
Rating: "5"
Amenities:
  - name: Main pool
    status: 50 metres, unheated, six lanes roped before 09:00
  - name: Changing
    status: Outdoor cubicles with blue doors
  - name: Lockers
    status: Coin operated, the coin comes back
  - name: Showers
    status: Cold outdoors, warm inside
  - name: Kiosk
    status: Tea and toast from 07:30
  - name: Sun terrace
    status: Full by noon in July
Schedule:
  - class: Early lane swim
    instructor: Lifeguards only
    time: Daily 06:30 to 09:00
  - class: Public swimming
    instructor: Lifeguards only
    time: 09:00 to 19:00
  - class: Adult improvers
    instructor: Lido swim teacher
    time: Wed 19:15
  - class: Last swim of the year
    instructor: Everyone
    time: Final Sunday of September
Session_Logs:
  - date: 2025-09-14
    cost: 5
    text: Twenty lengths in clear cold light. Nearly the end of the year here.
  - date: 2025-07-11
    cost: 5
    text: 07:00, fourth morning in a row. The only cool hour of the day.
  - date: 2025-07-08
    cost: 5
    text: First heat-wave swim before the tram.
  - date: 2025-06-15
    cost: 5
    text: Sunday evening, long light, almost empty.
  - date: 2025-05-10
    cost: 5
    text: First swim of the year. Fourteen degrees. Brief.
Companions: []
Resources:
- '[[⚕️ Heat-wave routine]]'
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
  *Fictional place.* An open-air pool on the north bank of the estuary: fifty metres of unheated water, a row of blue changing doors, and a view of the cranes across the river if you breathe on the right side. It opens in May and closes in September, and for those five months it is the best thing in the city before 08:00.

  This is the whole of [[🪁 Lido swimming]]. I am not fast. I swim twenty lengths, count badly, and get out when my hands stop working properly. In the July heat wave I came before work four mornings running, because the flat was 34 degrees and the water was not. That was also the week of [[🗞️ Heat closes Estuary Lido early for a week]]: the afternoons got so crowded that they shut the gates at four.

  - Kit lives in one bag by the door: [[🎒 Goggles and cap]], a towel, a coin for the locker.
  - In winter the gate is locked and the steam next door belongs to [[🎳 Northbank Sauna]].
  - When it closes, the lengths move indoors to [[🏋️ Northbank Pool]], and they are not the same lengths.

  **Tips for next time**

  - Before 07:30 or not at all in a heat wave.
  - **Count lengths in fours.** I lose track at any other number.
  - The third blue door from the left locks properly.
  - Tea from the kiosk afterwards is part of the swim, not a reward for it.
Dashboard_Prefix: SPORTS VENUE
Dashboard_Prefix_Color: "#6fd5b3"
syl-icon: 🏊
Resources_Urls: []
created: 2025-01-12
updated: 2025-09-14
demo: true
Favorite: true
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Establishments - Sports.png
Upcoming_Events:
- text: 'The August regatta: swim across the estuary (on the bucket list)'
  completed: false
---

```sylvics-view
EntityDashboardHero
```
