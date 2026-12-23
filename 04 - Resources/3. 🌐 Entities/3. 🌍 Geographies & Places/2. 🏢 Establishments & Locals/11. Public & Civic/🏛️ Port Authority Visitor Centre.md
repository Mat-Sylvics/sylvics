---
type: civic
Status: Seldom
Type: Visitor Centre
Location: '[[🏙️ Port Vellan|Port Vellan]], Greywater Docks'
Rating: "5"
Departments:
  - name: Viewing gallery
    status: Open to booked groups; individuals on open days
  - name: Live vessel wall
    status: Updates every few minutes; the same feed the open data comes from
  - name: Education room
    status: School groups on weekday mornings
  - name: Reception
    status: Ground floor; signs you in and keeps your bag
Requirements:
  - requirement: Photo identification
    notes: It is a working port building; no ID, no lift
  - requirement: A host or a booking
    notes: Hana signed me in as her guest
  - requirement: Visitor badge
    notes: Worn visibly, handed back on the way out
  - requirement: No photographs of the screens
    notes: The gallery view is fine
Session_Logs:
- date: 2025-10-29
  cost: 0
  text: Lunchtime with Hana. Forty minutes, most of it at the vessel wall. Went back to the data with better questions.
Companions:
  - "[[Hana Kobayashi]]"
Resources:
- '[[🗞️ Greywater terminal trials automated gate checks]]'
- '[[🔤 Dwell time]]'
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
Review: '*Fictional. The public face of [[🏢 Port Vellan Port Authority]], on the fourth floor of its building at Greywater Docks.*


  Two rooms. The first is a **viewing gallery**: a wall of glass over the container terminal, with fixed binoculars and a painted line on the floor showing where the quay ended in 1900. The second has models, a simulator for school groups, and one wall that is a single screen of live vessel data: every ship in the estuary and at anchor, with its berth, its scheduled time and its actual one.


  It is normally for booked groups. [[Hana Kobayashi]] works two floors up and got me in on a quiet Wednesday lunchtime, in the week I was cleaning the port''s open delay data for the course project.


  I stood in front of that wall for twenty minutes. I had spent the week with the same numbers as rows in a file, and here they were as ships. One was nine hours late and you could see it, sitting out past the bar, waiting for a berth that another late ship was still in. **Every delay in my spreadsheet was a queue I could have pointed at.**


  Hana said this is why she likes her job and also why she cannot watch films about the sea.


  My father would have stayed all afternoon and named the cranes.


  **Tips for next time**


  - The public open days are posted on the door downstairs. Take Jonas to the next one, for the 1900 quay line.

  - Stand at the **left end** of the glass: you can see Quay House and the terminal in one view.

  - Ask how the scheduled times on the wall are set. The answer explains half the oddities in the delay file.'
Dashboard_Prefix: PUBLIC & CIVIC
Dashboard_Prefix_Color: "#6fd5b3"
syl-icon: 🚢
Resources_Urls: []
created: 2025-10-31
updated: 2025-11-02
demo: true
Favorite: true
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Establishments - Civic.png
Upcoming_Events:
- text: The next public open day, with Jonas, for the 1900 quay line
  completed: false
---

```sylvics-view
EntityDashboardHero
```
