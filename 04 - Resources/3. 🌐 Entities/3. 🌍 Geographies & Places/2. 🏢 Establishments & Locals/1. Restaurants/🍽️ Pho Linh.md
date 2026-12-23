---
type: restaurant
Status: Regular
Cuisine: Other
Neighborhood: '[[🏙️ Port Vellan|Port Vellan]], Greywater Docks, two streets from Quay House'
Price: 1
Rating: "4"
Signature_Dishes:
  - dish: Pho with rare beef
    price: 11
    rating: 5
  - dish: Pho with tofu and mushrooms
    price: 10
    rating: 4
  - dish: Summer rolls, two
    price: 5
    rating: 4
  - dish: Iced coffee with condensed milk
    price: 3.5
    rating: 5
Session_Logs:
  - date: 2025-11-19
    cost: 14.5
    text: Scorecard weightings, first pass. No laptops on the counter, so Bao drew the interval in the steam on the window.
  - date: 2025-05-07
    cost: 14.5
    text: After the triage readout. Down 18 percent, somewhere between 9 and 27, and he told me which slide had rounded up.
Resources: []
Related_Files: []
Companions:
  - "[[Bao Nguyen]]"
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
  *Fictional.* A noodle counter two streets behind the office of [[🏢 Halden Freight Systems]]. Ten stools, a pot the size of a bin, herbs in a bucket on the counter.

  This is where [[Bao Nguyen]] and I go **after every readout**. It began as a way to get out of the building before anybody could ask a follow-up question in the corridor, and it has become the actual debrief. Bao will not give a number without its interval, and over a bowl of pho he will also tell me which of my slides overstated it.

  He orders in Vietnamese and is answered in the local accent, every time, with great affection on both sides.

  > [!note] The rule
  > No laptops on the counter. If the result needs a chart to defend it, it was not ready.

  In May it was the triage test: down 18 percent, somewhere between 9 and 27. In the autumn it was scorecard weightings, twice.
Dashboard_Prefix: RESTAURANT
Dashboard_Prefix_Color: "#f88b9e"
syl-icon: 🥢
Resources_Urls: []
created: 2025-01-26
updated: 2025-11-23
demo: true
Favorite: false
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Establishments - Restaurants.png
---

```sylvics-view
EntityDashboardHero
```
