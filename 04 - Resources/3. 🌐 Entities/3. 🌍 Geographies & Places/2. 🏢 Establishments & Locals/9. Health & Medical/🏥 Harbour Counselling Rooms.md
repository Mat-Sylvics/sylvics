---
type: medical
Status: Seldom
Type: Counselling
Emergency: "No"
Location: '[[🏙️ Port Vellan|Port Vellan]], Old Quay, second floor, the door without a sign'
Rating: "5"
Departments:
  - name: Bereavement counselling
    status: Six sessions, autumn 2019
  - name: Short-term counselling
    status: Blocks of six, reviewed at the fourth
  - name: First appointment
    status: By e-mail, an answer within the week
Insurance:
  - provider: Public scheme
    coverage: A waiting list in 2019, which I did not join
  - provider: Out of pocket
    coverage: All six, in 2019. Worth it.
Session_Logs:
  - date: 2019-10-24
    cost: 55
    text: Sixth and last. Walked back along the quay rather than take the tram.
  - date: 2019-09-19
    cost: 55
    text: First of six. Thursday, 17:30. Looked at the masts a good deal.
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
Review: '*Fictional place.* Three rooms above a chandler''s on Old Quay. Two armchairs that do not match, a window with masts in it, a box of tissues placed where you do not have to reach.


  I came here **six times in the autumn of 2019**, on Thursdays at 17:30, the year of [[🕰️ The phone call in March 2019]]. I had got through the spring and the summer by being useful, and in September there was nothing left to organise.


  I am not going to summarise the sessions. What I will write down is that it helped, that it was less dramatic than I feared, and that the most useful thing she said was a question about what I was doing on Saturday mornings now.


  **Why it stays in the list**


  I filed this note in the first week of January, with the dentist and the bike workshop, **on purpose**.


  A list of places I rely on that left this one out would be a tidier list and a less true one. And a thing I can find in ten seconds is a thing I might actually use.


  In July, in the middle of the low weeks, I opened it. I did not book. I wrote [[🧠 Flat, not sad]] instead, and part of how I could tell the difference between then and now was having this to compare it with: 2019 had a cause. July did not. I gave it three weeks, and it lifted.


  *If it had not, the e-mail address is the same.*'
Dashboard_Prefix: HEALTH
Dashboard_Prefix_Color: "#6fd5b3"
syl-icon: 🌿
Resources_Urls: []
created: 2025-01-05
updated: 2025-07-13
demo: true
Favorite: false
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Establishments - Health.png
Upcoming_Events: []
---

```sylvics-view
EntityDashboardHero
```
