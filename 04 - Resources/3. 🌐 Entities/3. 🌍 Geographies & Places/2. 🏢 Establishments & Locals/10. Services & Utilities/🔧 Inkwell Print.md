---
type: service
Status: Now and then
Type: Printing
Location: '[[🏙️ Port Vellan|Port Vellan]], Tannery District, round the corner from Brightwater'
Price: 1
Rating: "4"
Services:
- service: Black and white, stapled sets
  price: About 1.50 a set
  notes: Ten sets in fifteen minutes
- service: Laminating, card size
  price: 1.50 each
  notes: Matt, not gloss. Gloss reflects the extractor light.
- service: Colour, heavy paper
  price: More
  notes: Only for the one-page case study
- service: File by e-mail
  price: Free
  notes: Ready on arrival if sent before 16:00 the day before
Session_Logs:
- date: 2025-11-20
  text: Handouts for the metrics workshop, collected the afternoon before. Page numbers checked twice.
- date: 2025-04-11
  text: Ten sets for the pricing workshop, printed at opening time on the day.
- date: 2025-02-08
  text: Six dinner cards, laminated, in time for the pegboard.
Companions: []
Resources:
- '[[🔍 Laminated cards for the six weeknight dinners]]'
Related_Files: []
Resources_Urls: []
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
  - Mechanic
  - Barber
  - Dry Cleaner
  - Plumber
  - Tailor
  - Postal
  - Bank
  - Accountant
  - Cobbler
  - Locksmith
  - Printing
  - Recycling
  - Hairdresser
  - Laundrette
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
  icon: 🧰
  label: SERVICES
  key: Services
  type: sylvics_services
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
  icon: 🏠
  label: HOUSEHOLD
  key: ''
  type: link_table
  folder: ''
  options:
  - in=03 - Areas/4. 💰 Finances/2. Expenses/2. Bills
  - in=03 - Areas/4. 💰 Finances/2. Expenses/1. Subscriptions
  - in=03 - Areas/5. 🏡 Home & Environment/2. Inventory/Assets
  - in=03 - Areas/5. 🏡 Home & Environment/2. Inventory/Consumables
  - in=03 - Areas/5. 🏡 Home & Environment/3. Maintenance & Operations/Periodic Chores
  - in=03 - Areas/5. 🏡 Home & Environment/3. Maintenance & Operations/Periodic Repairs
  - in=03 - Areas/5. 🏡 Home & Environment/3. Maintenance & Operations/Improvement Projects
  - direction=both
  - column=Note:file
  - column=In:folder
  - column=Next date:Renewal_Date|Next_Due
  - sort=folder
  - limit=30
  - empty=No bill, routine or item is linked to this place yet.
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
Review: '*Fictional place.* A copy and print shop in the Tannery District with two big machines, a guillotine, and a laminator that the owner treats as the good china.


  Two kinds of job have gone through it.


  **The dinner cards.** Six cards, one for each weeknight dinner I can cook without thinking, laminated so that they survive the hob. They hang on the pegboard by the hob. Jonas calls them the menu. I had them done here in February and it remains the most useful thing I printed all year.


  **The workshop handouts.** For [[📂 Pricing workshop for Brightwater Studio]] I finished the materials at 22:00 the night before and was at this counter when it opened on 11 April: ten copies of three exercises and one case, stapled, with the page numbers in the wrong corner because I had not checked. Nobody noticed except me, for four hours. The client side of that day is [[🤝 Brightwater Studio - pricing workshop]].


  For [[🤝 Brightwater Studio - metrics workshop|the metrics workshop]] in November I sent the file two days ahead, like an adult.


  **Tips for next time**


  - **Send the file the day before.** Standing at a counter at 08:30 with a memory stick is not preparation.

  - Print one set, read it on paper, then print the other nine.

  - Ask for the staple top left. The default is two down the side, like a school play programme.'
Dashboard_Prefix: SERVICE
Dashboard_Prefix_Color: "#6fd5b3"
syl-icon: 📑
created: 2025-01-26
updated: 2025-11-20
demo: true
Favorite: false
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Establishments - Services.png
Upcoming_Events: []
---

```sylvics-view
EntityDashboardHero
```
