---
type: culture
Status: Want to Go
Type: Historic Site
Focus: Technology
Neighborhood: Mouth of the Vell estuary
Price: 1
Rating: "4"
Exhibitions:
- name: The lantern room and the original lens
  type: Permanent
  dates: Open days only
- name: Keepers' log books
  type: Permanent
  dates: Ground floor, open days only
- name: Public open days
  type: Recurring
  dates: Four a year; dates posted in spring
Session_Logs:
  - date: 2025-11-23
    cost: 0
    text: "From the sea wall at Marsh End: small enough to fit under a thumb. Not a visit. Logged so the list is honest."
  - date: 2025-05-11
    cost: 0
    text: From the cycle path, clear all the way out. Jonas said one day. We turned round.
Companions:
  - "[[Edith Brouwer]]"
  - "[[Jonas Reuter]]"
Resources: []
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
Review: '*Fictional place.* The lighthouse at the mouth of the [[🏞️ Vell Estuary]]: white with one black band, at the end of a causeway that floods. It is open to the public four days a year, and in all my years here I have managed none of them.


  I know it from three distances. From [[🎳 The estuary foot ferry]] it is a white mark that tells you which way is out. From [[🌳 Northbank cycle path]] on a clear Sunday it is the thing [[Jonas Reuter]] says we will cycle to one day, and we do not. From the sea wall at Marsh End it is small enough to fit under a thumb.


  It is also **the frame I keep failing to take**. Almost every roll for [[🪁 Film photography]] has one picture of it, and every one is a white post in the middle of a grey rectangle. The [[🎒 35 mm film camera]] has no long lens and the light is never where it should be. I have nine of these now. Seen together they are almost a project.


  [[Edith Brouwer]] says the keepers were the best-read men on the coast and the worst conversation. She would know: she talked to them by radio.


  > [!note] Why it is on the list

  > I want to stand in the lantern once and look back at the city from the place that everything arriving here sees first.'
Dashboard_Prefix: CULTURE
Dashboard_Prefix_Color: "#f2d16a"
syl-icon: 🗼
Resources_Urls: []
created: 2025-01-25
updated: 2025-11-23
demo: true
Favorite: false
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Establishments - Culture.png
Upcoming_Events:
- text: Find the 2026 open days when they are posted in spring and put all four in the calendar
  completed: false
- text: 'Check the tide table: the causeway decides the hours, not the notice'
  completed: false
- text: Load a fresh roll the night before, not on the causeway
  completed: false
- text: Ask Edith which keeper she used to talk to
  completed: true
---

```sylvics-view
EntityDashboardHero
```
