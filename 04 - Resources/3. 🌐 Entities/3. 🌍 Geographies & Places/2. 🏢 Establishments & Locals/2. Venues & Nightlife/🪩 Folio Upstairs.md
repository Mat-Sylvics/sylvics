---
type: venue
Status: Visited
Type: Event Space
Vibe: Intimate
Price: 1
Rating: "4"
Neighborhood: '[[🏙️ Port Vellan|Port Vellan]], Lantern Row'
Signature_Drinks:
  - dish: Glass of red from the trestle table
    price: 4
    rating: 2
  - dish: Tea from the urn
    price: 1.5
    rating: 3
Upcoming_Events:
  - text: First statistics reading group, 17 September
    completed: true
  - text: Chapter two, if the same four say yes
    completed: false
Session_Logs:
  - date: 2025-09-17
    cost: 4
    text: First statistics reading group. Four of us, chapter one, ninety minutes, one argument about medians.
  - date: 2024-10-24
    cost: 4
    text: A reading, with Noor. On the tram she named the paragraph that should have gone.
Companions:
  - "[[Bao Nguyen]]"
  - "[[Noor Haddad]]"
Resources: []
Related_Files: []
Header_Schema:
- color: '#ec4899'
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
  icon: 🏷️
  label: Type
  key: Type
  type: select
  options:
  - Club
  - Bar
  - Lounge
  - Concert Hall
  - Pub
  - Dive Bar
  - Cinema
  - Event Space
  formula: ''
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: ✨
  label: Vibe
  key: Vibe
  type: select
  options:
  - Energetic
  - Chill
  - Intimate
  - Loud
  - Divey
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
- color: '#ec4899'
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
- color: '#ec4899'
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
- color: '#ec4899'
  icon: 🗓️
  label: NEXT TIME
  key: Upcoming_Events
  type: sylvics_upcoming_events
  folder: ''
  options: []
  options2: []
  width: 50%
  hideZero: false
  allowCreate: true
  itemName: PLAN
  itemNames: plans
  hideProgress: true
  hideDone: true
  noStretch: true
  slimEmpty: true
- color: '#ec4899'
  icon: 🍸
  label: AT THE BAR
  key: Signature_Drinks
  type: sylvics_menu_tracker
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#ec4899'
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
- color: '#ec4899'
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
- color: '#ec4899'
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
- color: '#ec4899'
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
- color: '#ec4899'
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
- color: '#ec4899'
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
- color: '#ec4899'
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
- color: '#ec4899'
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
- color: '#ec4899'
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
Dashboard_Header_Color: "#ec4899"
Strip_Emojis: true
Inherit_Blueprint: ""
cssclasses:
  - sylvics-dashboard
sylvics-up: "[[0. Establishments Masterpage]]"
sylvics-fullscreen: true
Dashboard_Prefix: VENUE
Dashboard_Prefix_Color: "#f391c1"
syl-icon: 🪑
Review: '*Fictional place.* The room above [[🛒 Folio Books]] on Lantern Row: forty folding chairs, a lectern nobody uses, a window onto the street and the smell of the shop coming up the stairs. Readings most Thursdays, and on the nights between the room is lent to reading groups for the price of buying something downstairs.


  I used to come as audience. [[Noor Haddad]] edits non-fiction, and for years she brought me to hear her authors and told me on the way home which paragraph they should have cut.


  On 17 September I came as the person at the front. **[[🎫 First statistics reading group]]**: four people, chapter one of [[📕 The Art of Statistics]], an idea that had sat for months in [[🔍 A statistics reading group at Halden]]. [[Bao Nguyen]] came, which made it real, because Bao knows more statistics than I do and asks as though he does not. I talked for ten minutes about why a product team should read a statistics book together and then, mercifully, stopped and asked a question.


  Four is a good number. Nobody can hide and nobody has to perform.


  **Tips for next time**


  - The shop shuts at 19:00 and the stairs stay open. Buy the book first.

  - The chairs are the penalty for staying past nine.'
Resources_Urls: []
created: 2025-09-17
updated: 2025-09-18
demo: true
Favorite: false
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Establishments - Venues.png
---

```sylvics-view
EntityDashboardHero
```
