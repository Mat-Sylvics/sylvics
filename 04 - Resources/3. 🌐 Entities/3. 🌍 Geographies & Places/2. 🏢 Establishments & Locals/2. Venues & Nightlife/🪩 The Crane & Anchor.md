---
type: venue
Status: Visited
Type: Pub
Vibe: Loud
Price: 2
Rating: "3"
Neighborhood: '[[🏙️ Port Vellan|Port Vellan]], Old Quay'
Signature_Drinks:
  - dish: Half of dark mild
    price: 3
    rating: 4
  - dish: Lime and soda
    price: 2
    rating: 3
  - dish: Salt and vinegar crisps, which are the menu
    price: 1.5
    rating: 3
Upcoming_Events:
  - text: Dov's farewell, 26 June
    completed: true
  - text: The next one. There is always a next one.
    completed: false
Session_Logs:
  - date: 2025-06-26
    cost: 14
    text: Dov's farewell. Three minutes, no notes. Home on the late tram with the card I forgot to give him.
Companions:
  - "[[Callum Reid]]"
  - "[[Dov Almasi]]"
  - "[[Priya Raman]]"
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
  label: SIGNATURE DRINKS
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
syl-icon: 🍺
Review: |-
  *Fictional place.* A pub on Old Quay with a low ceiling, a brass rail and a back room that [[🏢 Halden Freight Systems]] has been booking for leaving drinks since before I joined. Nobody chose it. It is simply where the tram from Quay House stops being a commute.

  I have said goodbye to eleven colleagues in that back room, [[Anouk Visser]] among them when she left for Routewise. The form never changes: a card that went round too late, a tab somebody senior opens and closes early, one speech, and [[Callum Reid]] by the fruit machine explaining who will be next. He has survived three reorganisations and predicted the fourth to the week, so people listen.

  **[[🎫 Dov's farewell drinks]], on 26 June, was the one that counted.** [[Dov Almasi]] hired me. He stood where they all stand, under the framed tide table, and spoke for three minutes without notes and without blaming anyone, which was more grace than the spring had earned. [[Priya Raman]] came across from Platform. I stayed until the tab closed and then a little longer.

  It is not a good pub. The mild is fine, the crisps are the menu, and the room punishes anyone with a quiet voice. I have a fondness for it that I would not defend.

  > [!note] Callum's rule
  > Never be the last to leave your own leaving drinks. He intends to demonstrate it eventually.

  **Tips for next time**

  - Back room, far end, or you will spend the evening holding coats by the door.
  - Eat first. **Crisps are not dinner**, as established more than once.
  - Sign the card on the day it starts going round, not the day it is handed over.
  - Stand near whoever is leaving for the speech. They remember who was close.
Resources_Urls: []
created: 2025-01-15
updated: 2025-06-27
demo: true
Favorite: false
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Establishments - Venues.png
---

```sylvics-view
EntityDashboardHero
```
