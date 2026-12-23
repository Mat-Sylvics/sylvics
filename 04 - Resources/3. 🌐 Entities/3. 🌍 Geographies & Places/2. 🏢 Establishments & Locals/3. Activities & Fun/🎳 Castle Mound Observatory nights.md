---
type: activity
Status: Visited
Type: Open Evening
Vibe: Family-Friendly
Neighborhood: '[[🏙️ Port Vellan|Port Vellan]], Castle Mound'
Price: 1
Rating: "4"
Highlights:
  - highlight: Telescopes on the grass
    notes: Shorter queue than the dome and the view is no worse
  - highlight: A torch for the path
    notes: Unlit from the keep; point it at the ground
  - highlight: One more layer
    notes: Always colder on the mound than in Fennick
  - highlight: Coins for the tin
    notes: Free otherwise, and they bring an urn of tea
Session_Logs:
- date: 2025-03-14
  cost: 2
  text: Lunar eclipse at moonset, my birthday. Cloud from horizon to horizon. Stayed for the commentary.
- date: 2025-09-07
  cost: 5
  text: 'Lunar eclipse at moonrise with Jonas, from the south wall of the keep with a flask: a red moon over the cranes. Saturn through somebody''s telescope afterwards, with the rings tilted nearly edge-on.'
Companions:
  - "[[Jonas Reuter]]"
Resources:
- '[[🗞️ Total lunar eclipse on 7 September 2025]]'
Related_Files: []
Header_Schema:
- color: '#06b6d4'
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
  - Bowling
  - Arcade
  - Escape Room
  - Go-Kart
  - Mini Golf
  - Laser Tag
  - Trampoline Park
  - Theme Park
  - Water Park
  - Games Café
  - Workshop
  - Market
  - On the Water
  - Sauna
  - Open Evening
  - Other
  formula: ''
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: ✨
  label: Vibe
  key: Vibe
  type: select
  options:
  - Retro
  - Modern
  - Family-Friendly
  - Competitive
  - Chill
  - Energetic
  - Adventurous
  - Loud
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
- color: '#06b6d4'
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
- color: '#06b6d4'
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
- color: '#06b6d4'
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
- color: '#06b6d4'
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
- color: '#06b6d4'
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
- color: '#06b6d4'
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
- color: '#06b6d4'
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
- color: '#06b6d4'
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
- color: '#06b6d4'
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
- color: '#06b6d4'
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
- color: '#06b6d4'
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
- color: '#06b6d4'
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
Dashboard_Header_Color: "#06b6d4"
Strip_Emojis: true
Inherit_Blueprint: ""
cssclasses:
  - sylvics-dashboard
sylvics-up: "[[0. Establishments Masterpage]]"
sylvics-fullscreen: true
Review: |-
  *Fictional. The city astronomy society's public evenings at its small dome on [[🌳 Castle Mound]].*

  A green copper dome the size of a garden shed, one old refractor inside it, and half a dozen members who set up their own telescopes on the grass and let strangers look through them. Free, with a tin for donations. They open for anything worth seeing and post the dates on the gate.

  I first went for [[🗞️ Total lunar eclipse on 14 March 2025]], which fell on my birthday. From here only the beginning was going to be visible, low in the west before the moon set. Alarm at 05:40, up the hill in the dark, about twenty people and an urn of tea. **We saw cloud.** A man in a woolly hat narrated what was happening behind it, minute by minute, and everyone stayed until it was over anyway.

  I went back for the September eclipse with [[Jonas Reuter]] and a flask, and that time the moon came up over the docks already dark red.

  It is the least cynical place in the city.

  **Tips for next time**

  - The path from the keep is unlit. Bring a torch and point it at the ground, or the members will ask you to.
  - It is always colder on the mound than in Fennick. One more layer than seems sensible.
  - Ask to look through the small telescopes on the grass. The queue for the dome is long and the view is not better.
  - Coins for the tin.
Dashboard_Prefix: ACTIVITY
Dashboard_Prefix_Color: "#69d3e5"
syl-icon: 🔭
Resources_Urls: []
created: 2025-03-14
updated: 2025-09-08
demo: true
Favorite: false
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Establishments - Activities Quay.png
Upcoming_Events: []
---

```sylvics-view
EntityDashboardHero
```
