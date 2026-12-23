---
type: medical
Status: Seldom
Type: Specialist
Emergency: No
Location: "[[🏙️ Port Vellan|Port Vellan]], Marsh End, two stops before Chalkline"
Rating: "5"
Departments:
  - name: Hand and finger rehabilitation
    status: Ilse's speciality; most of her list are climbers
  - name: Sports physiotherapy
    status: Three therapists, shoulders and knees mostly
  - name: Return-to-climbing testing
    status: Loading pin, then the fingerboard on the wall
  - name: Taping
    status: Taught once, on 21 March, and expected to be remembered
Insurance:
- provider: Out of pocket
  coverage: Every visit
- provider: Public scheme
  coverage: Only with a hospital referral; mine came from the GP
Session_Logs:
- date: 2025-09-12
  cost: 55
  text: Discharged after six months. She shook my left hand, on purpose.
- date: 2025-08-08
  cost: 55
  text: 14 kg on the pin. Crimps on big holds from Monday.
- date: 2025-07-18
  cost: 55
  text: Crimping on big holds allowed from August.
- date: 2025-06-27
  cost: 55
  text: 10 kg on the pin. Open-hand hangs allowed.
- date: 2025-06-05
  cost: 55
  text: Moved from the Friday for the Averley train. One more plate on the curls, better form, no pain the day after.
- date: 2025-05-16
  cost: 55
  text: '8 kg. Homework for Lisbon: a tin of beans in a tote bag.'
- date: 2025-04-25
  cost: 55
  text: 6 kg on the loading pin.
- date: 2025-04-04
  cost: 55
  text: Swelling down. Start the no-hang curls at 2 kg.
- date: 2025-03-21
  cost: 55
  text: Mild A2 pulley strain. Six weeks without crimping, months before full load.
Companions:
  - "[[Ilse Verhoeven]]"
Resources:
  - "[[🏥 Fennick Family Practice]]"
Related_Files: []
Header_Schema:
  - color: "#10b981"
    icon: 🚦
    label: How often
    key: Status
    type: select
    options:
      - Regular
      - Now and then
      - Seldom
      - Avoid
    formula: ""
    folder: ""
    hideZero: false
    subFormula: "const f = p.Favorite === true || p.Favorite === 'true'; return f ? '<span style=\"color:#f472b6;\">♥ Favourite</span>' : '<span style=\"opacity:.35;\" title=\"Not a favourite: click to change\">♡</span>';"
    subFields:
      - key: Favorite
        label: Favourite
        type: toggle
    subTitle: Favourite
  - color: "#e5e7eb"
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
    formula: ""
    folder: ""
    hideZero: false
    subFields:
      - key: Emergency
        label: Takes emergencies
        type: select
        options:
          - Yes
          - No
    subFormula: "return p.Emergency === 'Yes' ? '🚑 Takes emergencies' : '<span style=\"opacity:.45;\">No emergency care</span>';"
    subTitle: Emergency care
  - key: Last_Visit
    label: Last visit
    icon: 🗓️
    type: formula
    options: []
    formula: "const s = v => v && v.toISODate ? v.toISODate() : v instanceof Date ? v.toISOString().slice(0, 10) : String(v || '').slice(0, 10); const L = (p.Session_Logs || []).map(l => s(l && l.date)).filter(x => /^\\d{4}-\\d{2}-\\d{2}$/.test(x)).sort(); if (!L.length) return {html: '<span style=\"opacity:.45;font-weight:500;font-size:.72em;\">Nothing logged yet</span>'}; const [y, m, d] = L[L.length - 1].split('-').map(Number); return d + ' ' + ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'][m - 1] + ' ' + y;"
  - color: "#e5e7eb"
    icon: 📍
    label: Location
    key: Location
    type: text
    options: []
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: ⭐
    label: Rating
    key: Rating
    type: stars
    options: []
    formula: ""
    folder: ""
    hideZero: false
    whenLabel:
      key: Status
      match: ^(Want to Go|Want to Visit|Wishlist|Planning|Bucket List)$
      label: Want it
      icon: 💭
Dashboard_Layout:
  - color: "#10b981"
    icon: 📋
    label: Overview
    key: ""
    type: tab_marker
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#10b981"
    icon: 📝
    label: MY TAKE
    key: Review
    type: textarea
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
    autoHeight: true
  - color: "#10b981"
    icon: 🪪
    label: INSURANCE
    key: Insurance
    type: sylvics_insurance
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
    noStretch: true
  - color: "#10b981"
    icon: 🗓️
    label: NEXT TIME
    key: Upcoming_Events
    type: sylvics_upcoming_events
    folder: ""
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
  - color: "#10b981"
    icon: 🧾
    label: Details
    key: ""
    type: tab_marker
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#10b981"
    icon: 🏬
    label: SERVICES
    key: Departments
    type: sylvics_departments
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#10b981"
    icon: 🗓️
    label: Log
    key: ""
    type: tab_marker
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#10b981"
    icon: 🗒️
    label: VISITS
    key: Session_Logs
    type: maintenance_log
    folder: ""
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
  - color: "#10b981"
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
  - color: "#10b981"
    icon: 📓
    label: IN THE JOURNAL
    key: ""
    type: journal_mentions
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    hideEmpty: true
  - color: "#10b981"
    icon: 🔗
    label: Links
    key: ""
    type: tab_marker
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#10b981"
    icon: 🩸
    label: BLOOD PANELS
    key: ""
    type: custom_dataview
    folder: 🩸 0. Bloodwork Masterpage
    options:
      - TABLE WITHOUT ID file.link AS "Panel", Date, Physician FROM "03 - Areas/1. 🏋️ Health/3. Medical & Bio/Bloodwork" WHERE contains(string(Clinic), this.file.name) SORT Date DESC LIMIT 25
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    hideEmpty: true
  - color: "#10b981"
    icon: 📚
    label: RESOURCES
    key: Resources
    type: resource_grid
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    fill: true
    noStretch: true
  - color: "#10b981"
    icon: 🔗
    label: LINKED FROM
    key: ""
    type: linked_from
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    hideEmpty: true
    fill: true
    groupByKind: true
    notInText: true
  - color: "#10b981"
    icon: ⏹️
    label: END OF TABS
    key: ""
    type: end_tabs
    folder: ""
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
Review: '*Fictional place.* A physiotherapy clinic on the first floor above a bike shop in Marsh End, close enough to the climbing wall that half the waiting room has chalk on its trousers. There is a fingerboard screwed to the wall of the treatment room, which tells you who the customers are.


  I was sent here by [[Miriam Weiss|Dr Weiss]] on 18 March and saw [[Ilse Verhoeven]] three days later. She climbs herself. She put a rubber band round a pencil and explained that the band was the pulley, the pencil was the tendon, and mine was **stretched, not snapped**. That is [[🩹 2025-03-15 - Left ring finger A2 pulley strain]] in one sentence, and it was the first time since the pop that I stopped imagining surgery.


  Nine visits between 21 March and 12 September, every two to three weeks. The plan she wrote is [[🦾 Finger pulley return protocol]]. The injury itself is in [[🩹 2025-03-15 - Left ring finger A2 pulley strain]].


  What I liked:


  - She gives **homework and checks it**. The loading pin went from 2 kg to 14 kg because somebody was going to ask.

  - She never said *listen to your body*. She said *here is the number, stay under it*.

  - When I asked in June whether I could test a deadlift without straps, she said no and did not soften it.


  It was an irritation, not a tragedy. But I would not have known that without her.


  **What I was allowed, and from when**


  - *21 March 2025.* Slabs and open hands. Nothing small, nothing that hangs.

  - *4 April 2025.* Loading-pin curls, 2 kg.

  - *27 June 2025.* Open-hand hangs.

  - *11 August 2025.* Crimps on big holds.

  - *12 September 2025.* Everything, including the yellow ones.'
Dashboard_Prefix: HEALTH
Dashboard_Prefix_Color: "#6fd5b3"
syl-icon: 💪
Resources_Urls: []
created: 2025-03-21
updated: 2025-09-12
demo: true
Favorite: true
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Establishments - Health.png
Upcoming_Events: []
---

```sylvics-view
EntityDashboardHero
```
