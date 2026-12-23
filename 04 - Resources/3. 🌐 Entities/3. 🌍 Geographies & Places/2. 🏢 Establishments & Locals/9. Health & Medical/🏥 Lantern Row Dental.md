---
type: medical
Status: Now and then
Type: Dentist
Emergency: "No"
Location: '[[🏙️ Port Vellan|Port Vellan]], Lantern Row, first floor'
Rating: "4"
Departments:
- name: Check-ups
  status: Dr Mehta, twenty minutes
- name: Hygienist
  status: The clean, roughly once a year, the room on the left
- name: Fillings
  status: One, in 2023, upper left
- name: X-rays
  status: On site, every second year
Insurance:
- provider: Public scheme
  coverage: Check-ups
- provider: Out of pocket
  coverage: The clean
Session_Logs:
- date: 2025-09-04
  text: Check-up and clean. Nothing. Coffee next door, drunk mostly down the left side.
- date: 2025-03-06
  cost: 0
  text: Check-up. Nothing to report, said twice.
- date: 2024-08-20
  cost: 0
  text: Check-up. Asked about grinding. I blamed a launch that had not happened yet.
- date: 2023-11-21
  text: Check-up and clean. Nothing.
- date: 2023-02-14
  text: First visit after two years of meaning to. One small filling, upper left, second molar. He showed me the picture and I agreed with it.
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
  - Hospital
  - Clinic
  - Pharmacy
  - Dentist
  - Specialist
  - Optometrist
  - Vet
  - Laboratory
  - Counselling
  - Other
  formula: ''
  folder: ''
  hideZero: false
  subFields:
  - key: Emergency
    label: Takes emergencies
    type: select
    options:
    - 'Yes'
    - 'No'
  subFormula: 'return p.Emergency === ''Yes'' ? ''🚑 Takes emergencies'' : ''<span style="opacity:.45;">No emergency care</span>'';'
  subTitle: Emergency care
- key: Last_Visit
  label: Last visit
  icon: 🗓️
  type: formula
  options: []
  formula: 'const s = v => v && v.toISODate ? v.toISODate() : v instanceof Date ? v.toISOString().slice(0, 10) : String(v || '''').slice(0, 10); const L = (p.Session_Logs || []).map(l => s(l && l.date)).filter(x => /^\d{4}-\d{2}-\d{2}$/.test(x)).sort(); if (!L.length) return {html: ''<span style="opacity:.45;font-weight:500;font-size:.72em;">Nothing logged yet</span>''}; const [y, m, d] = L[L.length - 1].split(''-'').map(Number); return d + '' '' + [''Jan'',''Feb'',''Mar'',''Apr'',''May'',''Jun'',''Jul'',''Aug'',''Sep'',''Oct'',''Nov'',''Dec''][m - 1] + '' '' + y;'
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
  icon: 🪪
  label: INSURANCE
  key: Insurance
  type: sylvics_insurance
  folder: ''
  options: []
  options2: []
  width: 50%
  hideZero: false
  allowCreate: true
  noStretch: true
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
  icon: 🏬
  label: SERVICES
  key: Departments
  type: sylvics_departments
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
  width: 100%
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
  width: 100%
  hideZero: true
  allowCreate: true
  fill: true
  noStretch: true
  hideEmpty: true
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
  icon: 🩸
  label: BLOOD PANELS
  key: ''
  type: custom_dataview
  folder: 🩸 0. Bloodwork Masterpage
  options:
  - TABLE WITHOUT ID file.link AS "Panel", Date, Physician FROM "03 - Areas/1. 🏋️ Health/3. Medical & Bio/Bloodwork" WHERE contains(string(Clinic), this.file.name) SORT Date DESC LIMIT 25
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
  hideEmpty: true
- color: '#10b981'
  icon: 📚
  label: RESOURCES
  key: Resources
  type: resource_grid
  folder: ''
  options: []
  options2: []
  width: 100%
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
  width: 100%
  hideZero: false
  allowCreate: true
  hideEmpty: true
  fill: true
  groupByKind: true
  notInText: true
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
Review: '*Fictional place.* Dr Sanjay Mehta''s practice, up one flight of stairs on Lantern Row, with a ceiling poster of a coral reef that I now know better than any real place under water.


  He is quick, exact and says *nothing to report* as though it were a small personal disappointment. The interval is meant to be **six months**. In practice it is whenever the reminder in my phone fires and I stop pretending not to have seen it. Dates, and the one filling I have ever had, are in [[Dental record]].


  Two visits in 2025: 6 March, five days before the launch, when he asked again whether I grind my teeth and I said *ask me next week*; and 4 September, a check-up and a clean.


  The ritual afterwards is fixed. [[☕ Lantern Coffee]] is next door, and I go in **with half a face** and order by pointing. Marek Zielinski has stopped asking.


  **Tips for next time**


  - Set the next reminder **on the pavement outside**, before the coffee. It is the only one I obey.

  - No coffee for an hour after a clean. I learn this each time and it is in the record in writing.

  - Take the 08:30. By eleven he is running a quarter of an hour behind and apologising for it.

  - The stairs are steep and there is no lift. Worth knowing for Mum.'
Dashboard_Prefix: HEALTH
Dashboard_Prefix_Color: "#6fd5b3"
syl-icon: 🦷
Resources_Urls: []
created: 2025-01-19
updated: 2025-09-04
demo: true
Favorite: false
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Establishments - Health.png
Upcoming_Events:
- text: Check-up around March 2026, when the phone reminder fires
  completed: false
---

```sylvics-view
EntityDashboardHero
```
