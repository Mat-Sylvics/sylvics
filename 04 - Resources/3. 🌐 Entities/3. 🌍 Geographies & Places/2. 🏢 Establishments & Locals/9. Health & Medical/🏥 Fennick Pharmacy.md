---
type: medical
Status: Now and then
Type: Pharmacy
Emergency: "No"
Location: '[[🏙️ Port Vellan|Port Vellan]], Fennick Row, next to the newsagent'
Rating: "4"
Departments:
  - name: Prescriptions
    status: Ready in ten minutes, or the next morning if ordered in
  - name: Over the counter
    status: Behind the counter more than you would think
  - name: Advice
    status: Unprompted and good
  - name: Travel kit
    status: Plasters, rehydration salts, the small tubes
Insurance:
  - provider: Public scheme
    coverage: Prescription items, less the flat charge
  - provider: Out of pocket
    coverage: Supplements, throat lozenges, anything in October
Session_Logs:
- date: 2025-10-13
  text: Lozenges, paracetamol, a look over the glasses. She asked how long. I said since the train.
- date: 2025-10-01
  text: Vitamin D for the winter. Restart date written on the box.
- date: 2025-05-14
  text: 'Travel kit for Lisbon: plasters and the small sunscreen.'
- date: 2025-02-24
  text: Iron, first box. Three questions, one of them about tea.
Companions: []
Resources:
- '[[💊 Zinc lozenges]]'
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
Review: |-
  *Fictional place.* The pharmacy on Fennick Row, green cross, one counter, a set of scales by the door that nobody has stood on in my lifetime.

  The pharmacist **asks follow-up questions**. Not the scripted one about other medicines: real ones. When I handed over the prescription for [[💊 Iron]] in February she asked what I ate with it, when I drank coffee, and whether anyone had told me about tea. Nobody had. I moved the second coffee by two hours because of a conversation over a counter.

  She is also the reason [[💊 Vitamin D]] starts on 1 October rather than whenever I remember: she writes the restart date on the box in biro.

  I find the questions slightly exposing and entirely correct. Jonas goes to the chain pharmacy by the tram stop, where nobody asks anything, and I think that is why.
Dashboard_Prefix: HEALTH
Dashboard_Prefix_Color: "#6fd5b3"
syl-icon: 💊
Resources_Urls: []
created: 2025-01-12
updated: 2025-10-16
demo: true
Favorite: false
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Establishments - Health.png
Upcoming_Events: []
---

```sylvics-view
EntityDashboardHero
```
