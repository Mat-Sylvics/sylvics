---
type: restaurant
Status: Regular
Cuisine: Other
Neighborhood: '[[🏙️ Port Vellan|Port Vellan]], Greywater Docks, top floor of Quay House'
Price: 1
Rating: "3"
Signature_Dishes:
  - dish: Soup of the day with bread
    price: 4.2
    rating: 5
  - dish: The hot dish
    price: 6.8
    rating: 3
  - dish: Salad bar, by weight
    price: 5.5
    rating: 3
  - dish: Filter coffee from the urn
    price: 1.2
    rating: 2
Session_Logs:
  - date: 2025-09-11
    cost: 4.2
    text: A Thursday, by mistake. The queue was at the lifts by 12:10 and I took the soup back to my desk.
  - date: 2025-01-14
    cost: 8.4
    text: "Tuesday planning with Priya at 11:45: two soups, one tray, one argument about the checklist."
Resources: []
Related_Files: []
Companions:
  - "[[Priya Raman]]"
  - "[[Callum Reid]]"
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
Review: '*Fictional.* The staff canteen on the top floor of [[☕ Quay House|Quay House]], under a glass roof, which is where the name comes from and also why it is 28 degrees up there in July. It belongs to [[🏢 Halden Freight Systems]] and is subsidised just enough that nobody complains in writing.


  **The soup is good.** Properly good: made that morning, different every day, with bread that has a crust. It is what I eat when there is no time, which is most office days.


  **The Thursday queue is not.** Everybody is in on Thursdays, the queue reaches the lifts by 12:10, and the room is so loud that I once agreed to a deadline I had not heard. Thursday is [[🍽️ The Herring House|Herring House]] day for a reason.


  Until the reorganisation this was where [[Priya Raman]] and I had our real planning meeting: Tuesday, 11:45, before the rush, two soups, one tray. She argued with the plan across the table and defended it in the room afterwards. Since May she is on another floor and in another value stream, and we manage it about once a month.'
Dashboard_Prefix: RESTAURANT
Dashboard_Prefix_Color: "#f88b9e"
syl-icon: 🥣
Resources_Urls: []
created: 2025-01-14
updated: 2025-09-11
demo: true
Favorite: false
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Establishments - Restaurants.png
---

```sylvics-view
EntityDashboardHero
```
