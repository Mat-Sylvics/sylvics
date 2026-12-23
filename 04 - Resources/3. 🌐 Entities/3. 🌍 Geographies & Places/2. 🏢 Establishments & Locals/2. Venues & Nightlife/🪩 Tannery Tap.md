---
type: venue
Status: Visited
Type: Bar
Vibe: Chill
Price: 2
Rating: "4"
Neighborhood: '[[🏙️ Port Vellan|Port Vellan]], Tannery District'
Signature_Drinks:
  - dish: Half of the pale, whatever is on tap four
    price: 3
    rating: 5
  - dish: Alcohol-free stout
    price: 4
    rating: 3
  - dish: Bag of peanuts
    price: 1.5
    rating: 4
Upcoming_Events:
  - text: After testing week, 21 November
    completed: true
  - text: After the next testing week, whenever Bram writes one in
    completed: false
Session_Logs:
  - date: 2025-11-21
    cost: 0
    text: One half, bought by Jamila, after 85, 50 and 115. Home by eight.
Companions:
- '[[Bram Keller]]'
- '[[Jamila Okafor]]'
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
syl-icon: 🍻
Review: '*Fictional place.* A taproom in the Tannery District, in the unit next door to [[🏋️ Foundry Barbell]]: twelve taps, long benches, a concrete floor and a dog that belongs to nobody in particular. Until about eight you can hear plates being dropped through the wall.


  [[Bram Keller]] has one rule about it. **One drink, after testing week, and not before.** Not after a good session, not after a bad one, not on a birthday. He says a reward you can have any Friday is not a reward, it is a habit, and he has views on which habits he coaches.


  So I have been here exactly once this year: Friday 21 November, the last day of [[🏋️ Testing week]]. The deadlift had gone up at seven that morning. I ran a workshop four streets away in the afternoon with chalk still on my trousers, and came back at six. Bram was there with the pencil behind his ear. [[Jamila Okafor]], who had shouted loudest, bought the round and would not discuss it. I had a half, and it was the best half of the year.


  The numbers are in [[🎯 Squat 85 kg and deadlift 115 kg]]. How we got there is in [[📂 Three strength blocks]].


  > [!note] Bram, when Jamila offered a second

  > *Leave one in the tank.*


  **Tips for next time**


  - Earn it or do not come. That is the whole policy.

  - The bench along the shared wall is warm in winter: the gym''s heating is on the other side.

  - **A half is the right size.**'
Resources_Urls: []
created: 2025-11-21
updated: 2025-11-22
demo: true
Favorite: false
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Establishments - Venues.png
---

```sylvics-view
EntityDashboardHero
```
