---
type: restaurant
Status: Regular
Cuisine: Other
Neighborhood: '[[🏙️ Port Vellan|Port Vellan]], Old Quay, on the harbour front'
Price: 1
Rating: "4"
Signature_Dishes:
  - dish: Plate of the day with bread
    price: 13.5
    rating: 4
  - dish: Pickled herring on rye
    price: 7.5
    rating: 5
  - dish: Fish soup, Thursdays
    price: 8
    rating: 4
  - dish: Fried plaice, when they have it
    price: 12
    rating: 4
Session_Logs:
  - date: 2025-12-18
    cost: 13.5
    text: "Last one of the year. Callum's forecast for 2026: one more reorganisation, smaller."
  - date: 2025-09-02
    cost: 0
    text: Sam's promotion lunch. A Tuesday, which confused the woman at the till.
  - date: 2025-05-08
    cost: 13.5
    text: After the triage readout. Callum asked what an interval was and then used it correctly by Friday.
  - date: 2025-01-09
    cost: 13.5
    text: First of the year. He gives the org chart until spring.
Resources:
- '[[🚉 Old Quay ferry landing]]'
Related_Files: []
Companions:
  - "[[Callum Reid]]"
  - "[[Sam Okoye]]"
Header_Schema:
- color: '#f43f5e'
  icon: 🚦
  label: How often
  key: Status
  type: select
  options:
  - Regular
  - Want to Go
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
  icon: 🍴
  label: Cuisine
  key: Cuisine
  type: select
  options:
  - Italian
  - Chinese
  - Japanese
  - Mexican
  - Indian
  - American
  - French
  - Mediterranean
  - Other
  formula: ''
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: 📍
  label: Location
  key: Neighborhood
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
- color: '#f43f5e'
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
- color: '#f43f5e'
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
- color: '#f43f5e'
  icon: 🍴
  label: SIGNATURE DISHES
  key: Signature_Dishes
  type: sylvics_menu_tracker
  folder: ''
  options: []
  options2: []
  width: 50%
  hideZero: false
  allowCreate: true
- color: '#f43f5e'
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
- color: '#f43f5e'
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
- color: '#f43f5e'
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
- color: '#f43f5e'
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
- color: '#f43f5e'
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
- color: '#f43f5e'
  icon: 🎟️
  label: EVENTS
  key: ''
  type: link_table
  folder: ''
  options:
  - in=03 - Areas/2. 🤝 Relationships & Social
  - skip=Masterpage
  - direction=in
  - column=Event:file
  - column=Date:Date
  - column=Status:Status
  - sort=Date
  - order=desc
  - limit=20
  - empty=No event note links this place yet.
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
  hideEmpty: true
- color: '#f43f5e'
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
- color: '#f43f5e'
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
- color: '#f43f5e'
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
Dashboard_Header_Color: "#f43f5e"
Strip_Emojis: true
Inherit_Blueprint: ""
cssclasses:
  - sylvics-dashboard
sylvics-up: "[[0. Restaurants Masterpage]]"
sylvics-fullscreen: true
Review: |-
  *Fictional.* A fish canteen on Old Quay: trays, a rail to slide them along, tiled walls, a view of the foot ferry. It has fed dock workers since before the docks moved to the south bank.

  **Thursday lunch with [[Callum Reid]]**, every week either of us is in, which this year was forty-four times. The plate of the day, bread, a glass of water: 13.50, and it has been 13.50 all year. We sit at the same end of the same long table.

  It is fifteen minutes from [[🏢 Halden Freight Systems]], which is the point. Nobody from the office walks that far, so it is the one place we say what we think. Callum has survived three reorganisations and narrated the fourth across this table.

  - 9 January: he gave the old structure *until spring*.
  - In March he named the week.
  - On 2 September I brought Sam here for his promotion lunch, and Callum, at the next table, pretended not to be listening.

  Not four stars for the cooking. Four stars for forty-four honest lunches.
Dashboard_Prefix: RESTAURANT
Dashboard_Prefix_Color: "#f88b9e"
syl-icon: 🐟
Resources_Urls: []
created: 2025-01-09
updated: 2025-12-18
demo: true
Favorite: true
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Establishments - Restaurants.png
---

```sylvics-view
EntityDashboardHero
```
