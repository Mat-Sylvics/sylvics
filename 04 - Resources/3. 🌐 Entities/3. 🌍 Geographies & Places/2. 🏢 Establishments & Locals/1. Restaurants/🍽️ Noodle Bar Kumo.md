---
type: restaurant
Status: "Regular"
Cuisine: Japanese
Neighborhood: '[[🏙️ Port Vellan|Port Vellan]], Marsh End, round the corner from Chalkline'
Price: 1
Rating: "4"
Signature_Dishes:
  - dish: Shoyu ramen, extra egg
    price: 13
    rating: 5
  - dish: Spicy miso ramen (Caleb's)
    price: 13.5
    rating: 4
  - dish: House pickles
    price: 3.5
    rating: 5
  - dish: Gyoza, six
    price: 6
    rating: 4
Session_Logs:
  - date: 2025-12-06
    cost: 0
    text: After the 6B, with Caleb and Hana. Caleb paid before I could, and said it was physics.
Resources:
- '[[🥘 Weeknight ramen]]'
- '[[🍿 Tampopo]]'
Related_Files: []
Companions:
  - "[[Caleb Ostrow]]"
  - "[[Hana Kobayashi]]"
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
  *Fictional.* A ramen counter with twelve stools and a steamed-up window, three minutes from [[🏋️ Chalkline Climbing]]. No bookings, no music, one cook.

  This is where a good Saturday on the wall ends, when it does not end at the market. **The order never changes**: shoyu ramen, extra egg, and the pickles, eaten with forearms that can barely lift the chopsticks. [[Caleb Ostrow]] has the spicy miso and pours his own tea from the flask under the counter, which the cook has stopped objecting to.

  On 6 December I sent my first 6B, and we came here, Caleb and Hana and I, and nobody made a speech. Caleb ordered me a second egg. That was the speech.

  My weeknight bowl at home borrows the shape of this and none of the skill.
Dashboard_Prefix: RESTAURANT
Dashboard_Prefix_Color: "#f88b9e"
syl-icon: 🍜
Resources_Urls: []
created: 2025-01-11
updated: 2025-12-06
demo: true
Favorite: true
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Establishments - Restaurants.png
---

```sylvics-view
EntityDashboardHero
```
