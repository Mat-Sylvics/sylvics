---
type: civic
Status: "Regular"
Type: Library
Location: '[[🏙️ Port Vellan|Port Vellan]], Fennick'
Rating: "5"
Departments:
  - name: Lending desk
    status: Monday to Saturday; self-service returns at any hour
  - name: Reading room
    status: Silent, twelve desks, sockets at eight of them
  - name: Children's library
    status: Mezzanine; story time on Wednesday afternoons
  - name: Reservations and inter-branch loans
    status: About four days from Central
  - name: Community noticeboard
    status: By the door; where the campaign started
Requirements:
  - requirement: Library card
    notes: Free with proof of address; mine dates from 2021
  - requirement: Reading-room desk
    notes: No booking, first come; full by 10:00 in exam weeks
  - requirement: Returns
    notes: Three weeks, renewable twice online
Session_Logs:
- date: 2025-12-07
  cost: 0
  text: Returned five books on the way out of the last revision session, before [[📌 Statistics II - Final exam]].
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
  *Fictional. The branch library for Fennick, four minutes from the flat.*

  Red brick, tall windows, a lending desk by the door and one long room of shelves with a mezzanine. The quiet room at the back has its own note, [[☕ Fennick Library reading room]], because that is where the revision happens. This note is for the building and the people who keep it open.

  I grew up in a library, so I am not neutral. This one does the ordinary things well: the reservations arrive when they say, the returns box works at midnight, and the woman on the Saturday desk knows which regulars want to be greeted and which do not.

  **The Thursday evenings.** For years the branch shut at 17:00 on Thursdays, the one weekday evening most of the street could have used it. There was a residents' campaign: a petition on the desk, a stall outside the bakery, [[Edith Brouwer]] from downstairs with a clipboard. I signed and wrote one letter. In September the council went further than anyone had asked, see [[🗞️ Fennick Library extends evening hours]].

  It has been open until 22:00 on weekdays since then, and [[🔹 Statistics practice, 25 minutes]] moved from the kitchen table to here on the nights Jonas has the studio people round.
Dashboard_Prefix: PUBLIC & CIVIC
Dashboard_Prefix_Color: "#6fd5b3"
syl-icon: 📖
Resources_Urls: []
created: 2025-01-12
updated: 2025-12-07
demo: true
Favorite: true
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Establishments - Civic.png
Upcoming_Events: []
---

```sylvics-view
EntityDashboardHero
```
