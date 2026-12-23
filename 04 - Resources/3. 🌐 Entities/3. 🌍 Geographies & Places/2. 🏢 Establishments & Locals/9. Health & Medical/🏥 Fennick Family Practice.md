---
type: medical
Status: Now and then
Type: Clinic
Emergency: "No"
Location: '[[🏙️ Port Vellan|Port Vellan]], Fennick, off Fennick Row'
Rating: "5"
Departments:
  - name: General practice
    status: Registered since 2020, Dr Weiss
  - name: Blood tests
    status: Tuesday and Thursday before 09:00, sent to Northbank
  - name: Vaccinations
    status: Nurse's room, end of the corridor
  - name: Referrals
    status: Written the same day, in my hand before I leave
  - name: Sick notes
    status: From the third day
Insurance:
  - provider: Public scheme
    coverage: Consultations, the annual check and standard panels
  - provider: Out of pocket
    coverage: Nothing so far, except the prescription charge at the pharmacy
Session_Logs:
- date: 2025-10-13
  cost: 0
  text: Temperature, throat, chest. Signed off until Wednesday. Told to sleep, which I did for fourteen hours.
- date: 2025-09-23
  cost: 0
  text: Ferritin follow-up at 07:40, the first appointment of the day, not fasted. Holding in range without the tablets.
- date: 2025-06-17
  cost: 0
  text: 'Ferritin recheck after sixteen weeks: back in range.'
- date: 2025-03-18
  cost: 0
  text: Left ring finger. Referred to a physiotherapist; letter in my hand by 08:40.
- date: 2025-02-20
  cost: 0
  text: 'Bloods at 07:50, fasting, then the annual check. Results by phone on the 24th: ferritin low, everything else fine, iron prescribed.'
- date: 2021-09-14
  cost: 0
  text: Tetanus, diphtheria and polio booster. Arm sore for two days.
Companions:
  - "[[Miriam Weiss]]"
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
Review: '*Fictional place.* My GP surgery: the ground floor of a brick corner building in Fennick, five minutes'' walk from the flat, with a waiting room that has had the same fish tank and the same three fish since I registered in 2020.


  My doctor is [[Miriam Weiss]], who is unhurried and **reads the whole chart before she looks up**. I have learned to wait for that rather than start talking into it.


  Three visits mattered in 2025:


  - **20 February.** The annual check, in the worst week of the winter. Bloods at 07:50, fasting, with a notebook in my bag that I did not open. The result is [[🩸 2025-02-20 - Annual blood panel]].

  - **18 March.** Three days after the pop in my finger. She pressed it in two places, said *not ruptured, but I am not the person to tell you what to do next*, and referred me to [[🏥 Estuary Physio]].

  - **13 October.** The Hamburg cold. Signed off until the Wednesday without my having to argue for it.


  Everything I have been injected with since 2020 happened in the room at the end of the corridor and is listed in [[Vaccination record]].


  > [!note]

  > The phone line opens at 08:00 and is engaged until 08:12. The online booking page works and nobody over fifty seems to know about it.


  **Tips for next time**


  - **Book the 08:20.** It is Dr Weiss''s first slot and the only one that runs on time. The nurse starts bloods at 07:40.

  - Fasting bloods: put a banana in the coat pocket the night before.

  - Bring the list. She will ask *anything else* once, and mean it, and I always remember the second thing on the stairs.

  - Results arrive two working days after a draw. Do not refresh the page on day one.'
Dashboard_Prefix: HEALTH
Dashboard_Prefix_Color: "#6fd5b3"
syl-icon: 🩺
Resources_Urls: []
created: 2025-01-05
updated: 2025-10-13
demo: true
Favorite: false
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Establishments - Health.png
Upcoming_Events:
- text: 'Annual check and bloods, February 2026: book the 08:20'
  completed: false
---

```sylvics-view
EntityDashboardHero
```
