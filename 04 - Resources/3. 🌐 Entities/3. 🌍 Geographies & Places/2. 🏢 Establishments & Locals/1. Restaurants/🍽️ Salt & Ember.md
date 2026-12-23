---
type: restaurant
Status: Regular
Cuisine: Other
Neighborhood: '[[🏙️ Port Vellan|Port Vellan]], Saltmarket'
Price: 4
Rating: "5"
Signature_Dishes:
  - dish: Charred leeks, brown butter, hazelnuts
    price: 11
    rating: 5
  - dish: Wood-oven flatbread with whipped beans
    price: 8
    rating: 5
  - dish: Whole turbot for the counter
    price: 68
    rating: 5
  - dish: Burnt-honey custard
    price: 8
    rating: 4
  - dish: Whatever the greens are, with something sharp
    price: 9
    rating: 4
Session_Logs:
  - date: 2025-06-28
    cost: 148
    text: Ines's birthday. Five of us and Mum's stick, hooked on the pass.
  - date: 2025-03-15
    cost: 0
    text: My birthday, eight at the counter. On Jonas's card at the family rate; I was not allowed to look.
Resources: []
Related_Files: []
Companions:
  - "[[Emil Reuter]]"
  - "[[Jonas Reuter]]"
  - "[[Ines Castellan]]"
  - "[[Agnes Castellan]]"
Header_Schema:
  - color: "#f43f5e"
    icon: 🚦
    label: How often
    key: Status
    type: select
    options:
      - Regular
      - Want to Go
      - Visited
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
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 📍
    label: Location
    key: Neighborhood
    type: text
    options: []
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 💰
    label: Price
    key: Price
    type: price_tier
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
  *Fictional, sadly.*

  [[Emil Reuter]]'s restaurant, two doors from the market hall: **34 seats, a wood oven, vegetables first**. The menu fits on a postcard and changes when the market does. Meat and fish appear as guests. The leeks are the main event and he knows it.

  Then there is the counter, eight stools along the pass, which is **where family sits**. You get the heat of the oven on your face and Emil's commentary whether you asked or not. He is loud in his kitchen and shy everywhere else, so this is the only place I really talk to him.

  I was there on opening night in March 2022, which is recorded as done in [[⭐ Eat at Emil's own restaurant on opening night]]. This year it got a good review in March and has been full ever since. He still keeps the counter for us.

  **2025 at the counter:**

  - 15 March: my 34th, eight of us, a whole turbot, and my left hand swelling quietly in my lap. See [[🗓️ Birthday dinner at Salt & Ember]].
  - 28 June: Ines's 31st, and Mum's first outing after the knee. The stool turned out to be the right height. Emil had checked.

  He also taught me [[🥘 Braised leeks with white beans]], in one sentence, and then made me do it.

  **Tips for next time**

  1. **Do not argue about the bill at the counter.** He will not let family pay the real price. Take him something afterwards.
  2. Ask for the counter by message, then telephone. He does not read messages during service.
  3. Eight is the most the counter holds, and the right number.
  4. Order the leeks even if you came for something else.
  5. Tell Noor half an hour earlier than everyone else.
Dashboard_Prefix: RESTAURANT
Dashboard_Prefix_Color: "#f88b9e"
syl-icon: 🔥
Resources_Urls: []
created: 2025-01-05
updated: 2025-10-19
demo: true
Favorite: true
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Establishments - Restaurants.png
---

```sylvics-view
EntityDashboardHero
```
