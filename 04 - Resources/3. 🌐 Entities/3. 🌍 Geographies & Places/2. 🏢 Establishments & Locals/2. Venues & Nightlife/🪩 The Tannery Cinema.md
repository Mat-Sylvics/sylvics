---
type: venue
Status: "Regular"
Type: Cinema
Vibe: Chill
Price: 1
Rating: "5"
Neighborhood: '[[🏙️ Port Vellan|Port Vellan]], Tannery District'
Signature_Drinks:
  - dish: Filter coffee in a real cup
    price: 2.5
    rating: 4
  - dish: Salted popcorn, small
    price: 3.5
    rating: 3
Upcoming_Events:
  - text: "Sunday matinee: The General"
    completed: true
  - text: "Sunday matinee: Perfect Days"
    completed: true
  - text: Pick one from the winter programme when it comes out
    completed: false
Session_Logs:
  - date: 2025-07-27
    cost: 9
    text: Perfect Days with Jonas. Walked home the long way.
  - date: 2025-01-12
    cost: 9
    text: The General with Jonas. He laughed before the jokes.
Companions:
  - "[[Jonas Reuter]]"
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
syl-icon: 🎞️
Review: |-
  *Fictional place.* Two screens in an old drying loft in the Tannery District, next door to [[🏛️ Tannery Museum]]. Repertory: old films, slow films, nothing with a sequel. [[Jonas Reuter]] and I go to the Sunday matinee a few times a year.

  Two this year. [[🍿 The General]] in January, which he says is about trains and I say is about logistics. [[🍿 Perfect Days]] in July, which I am still thinking about.

  Screen two, row F, the two seats on the aisle. The heating is either on or off.
Resources_Urls: []
created: 2025-01-12
updated: 2025-07-27
demo: true
Favorite: true
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Establishments - Venues.png
---

```sylvics-view
EntityDashboardHero
```
