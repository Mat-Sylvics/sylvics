---
type: culture
Status: "Regular"
Type: Museum
Focus: History
Neighborhood: '[[🏙️ Port Vellan|Port Vellan]], Old Quay'
Price: 1
Rating: "5"
Exhibitions:
  - name: "The tally room: clerks, ledgers and tide tables"
    type: Permanent
    dates: Ongoing, first floor
  - name: "Ship to shore: the radio room"
    type: Permanent
    dates: Ongoing, top floor. Edith's floor.
  - name: "Boxes: how the container remade the quay"
    type: Temporary
    dates: Spring to autumn 2025
  - name: Model of the quay in 1962
    type: Permanent
    dates: Ground floor, by the stairs
Session_Logs:
- date: 2025-11-30
  cost: 4
  text: Alone, an hour before closing. Tally room, then tea facing the water.
- date: 2025-06-01
  cost: 7
  text: Container exhibition with Edith. Entry free on the friends card; the 7 was two teas and a slice of cake she pretended not to want.
- date: 2025-02-22
  cost: 35
  text: 'Not a visit. Filled in the friends form Edith left on the stairs: 35 euros for the year.'
Companions:
  - "[[Edith Brouwer]]"
  - "[[Jonas Reuter]]"
Resources:
- '[[📖 Levinson on the container]]'
Related_Files: []
Header_Schema:
- color: '#eab308'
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
  - Museum
  - Monument
  - Art Gallery
  - Historic Site
  - Library
  - Theatre
  - Architecture
  - Church
  - Other
  formula: ''
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: 📚
  label: Focus
  key: Focus
  type: select
  options:
  - Art
  - History
  - Science
  - Nature
  - Technology
  - Music
  - Mixed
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
- color: '#eab308'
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
- color: '#eab308'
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
- color: '#eab308'
  icon: 🎨
  label: MUST-SEES
  key: Exhibitions
  type: sylvics_exhibitions
  folder: ''
  options: []
  options2: []
  width: 50%
  hideZero: false
  allowCreate: true
- color: '#eab308'
  icon: 🗓️
  label: NEXT TIME
  key: Upcoming_Events
  type: sylvics_upcoming_events
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
  itemName: PLAN
  itemNames: plans
  hideProgress: true
  hideDone: true
  noStretch: true
  slimEmpty: true
- color: '#eab308'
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
- color: '#eab308'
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
- color: '#eab308'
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
- color: '#eab308'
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
- color: '#eab308'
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
- color: '#eab308'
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
- color: '#eab308'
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
- color: '#eab308'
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
- color: '#eab308'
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
Dashboard_Header_Color: "#eab308"
Strip_Emojis: true
Inherit_Blueprint: ""
cssclasses:
  - sylvics-dashboard
sylvics-up: "[[0. Establishments Masterpage]]"
sylvics-fullscreen: true
Review: |-
  *Fictional place.* The port history museum on Old Quay, in the old harbour office: three floors, a tally room, a radio room, and a café that looks at the water it is describing. Small, serious, and the best explanation of my own industry that I know of in [[🏙️ Port Vellan]].

  I had been twice in ten years. Then [[Edith Brouwer]] talked me into the friends scheme in February ([[💸 Maritime Museum friends membership]], 35 euros a year, and she checks that I use it), and in May I read [[📕 The Box]] on a terrace in Lisbon. **I came back a different visitor.** The tally room used to be a room of ledgers. Now it is a room about what happens to a quay when the unit of work changes from a sack to a box, and I stood in it for forty minutes.

  On 1 June we went together to [[🎫 Container exhibition at the Maritime Museum]]. Edith was a ship's radio operator and reads a caption the way [[Noor Haddad]] reads a draft. She corrected two of them, out loud, to a volunteer who wrote both down.

  - Start on the top floor and work down. The building makes more sense in that order.
  - The model of the quay in 1962 has every crane numbered. My father would have checked the numbers.
  - [[🏛️ Crane No. 4]] stands outside, fifty metres along the quay, and is a separate argument.

  **Tips for next time**

  - **Take Edith.** Failing that, read the radio room captions as if she were standing behind you.
  - Sunday after 15:00 is nearly empty.
  - The friends card lives in the tram-pass sleeve. It has been forgotten once and that was enough.
  - Re-read the chapters on the docks in [[📕 The Box]] *before* the next temporary show, not after.
Dashboard_Prefix: CULTURE
Dashboard_Prefix_Color: "#f2d16a"
syl-icon: ⚓
Resources_Urls: []
created: 2025-01-11
updated: 2025-11-30
demo: true
Favorite: true
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Establishments - Culture.png
Upcoming_Events: []
---

```sylvics-view
EntityDashboardHero
```
