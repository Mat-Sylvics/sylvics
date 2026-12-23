---
type: civic
Status: Seldom
Type: Government
Location: '[[🏙️ Port Vellan|Port Vellan]], Saltmarket'
Rating: "2"
Departments:
  - name: Residents' registration
    status: Counters 1 to 6, appointment only
  - name: Passports and identity cards
    status: Counters 7 to 10, appointment only
  - name: Civil registry
    status: First floor; births, marriages, deaths
  - name: Information desk
    status: Walk-in, ground floor, no queue and no power
Requirements:
  - requirement: Appointment confirmation
    notes: Printed or on the phone; they scan the code at the door
  - requirement: Current passport or identity card
    notes: Even when expired
  - requirement: Biometric photo
    notes: The booth in the foyer works about half the time; get it done elsewhere
  - requirement: Proof of address
    notes: Tenancy agreement or a utility bill under three months old
  - requirement: Card payment
    notes: No cash at the counters
Session_Logs:
- date: 2021-10-04
  cost: 0
  text: Registered the move to Fennick with Jonas. Forty minutes including the wait.
Companions:
  - "[[Jonas Reuter]]"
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
  subFormula: 'const f = p.Favorite === true || p.Favorite === ''true''; const fav = f ? ''<span style="color:#f472b6;">♥ Favourite</span>'' : ''<span style="opacity:.35;" title="Not a favourite: click to change">♡</span>''; const s = v => v && v.toISODate ? v.toISODate() : v instanceof Date ? v.toISOString().slice(0, 10) : String(v || '''').slice(0, 10); const L = (p.Session_Logs || []).map(l => s(l && l.date)).filter(x => /^\d{4}-\d{2}-\d{2}$/.test(x)).sort(); if (!L.length) return fav; const [y, m, d] = L[L.length - 1].split(''-'').map(Number); return fav + ''<span style="opacity:.55;"> · last visit '' + d + '' '' + [''Jan'',''Feb'',''Mar'',''Apr'',''May'',''Jun'',''Jul'',''Aug'',''Sep'',''Oct'',''Nov'',''Dec''][m - 1] + '' '' + y + ''</span>'';'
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
  - Government
  - DMV
  - Court
  - Police
  - Fire
  - Community Center
  - Library
  - Cemetery
  - School
  - Square
  - Visitor Centre
  - Exam Hall
  - Other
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
  icon: 📄
  label: REQUIREMENTS
  key: Requirements
  type: sylvics_requirements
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
  label: ON SITE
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
Review: |-
  *Fictional, like the rest of [[🏙️ Port Vellan]].*

  A sandstone block with a clock tower on the north side of Saltmarket, built when the port was rich and wanted everyone to know. Inside: a marble stair, then a corridor of numbered counters under strip lights, which is where residents actually go.

  Two things bring me here: registering an address and renewing documents. Both need an appointment, and appointments are released online **at 08:00 on Mondays and are gone by 08:05**. I have watched the last slot disappear while typing my surname.

  The staff, once you are in front of them, are quick and kind. The system in front of the staff is the problem. It is a queue with a fixed service rate and no way of seeing its own length, and I think about it more than is healthy.

  Dates that matter are in [[Passport and ID renewal dates]]. My passport runs out in July 2026, so this note is about to become active again.

  **Tips for next time**

  1. Be logged in **before** 08:00 with the form already filled. The slots go to whoever presses first.
  2. Earliest appointment of the day if there is a choice: the counters run late by eleven.
  3. Take every document in the list even if the website says three of them are optional.
  4. The café on the square side does a better coffee than anything inside, and you will have time for it.
Dashboard_Prefix: PUBLIC & CIVIC
Dashboard_Prefix_Color: "#6fd5b3"
syl-icon: 🏛️
Resources_Urls: []
created: 2025-01-19
updated: 2025-12-08
demo: true
Favorite: false
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Establishments - Civic.png
Upcoming_Events:
- text: 'Passport renewal at the counter, January 2026: one photograph, the old passport, the form'
  completed: false
---

```sylvics-view
EntityDashboardHero
```
