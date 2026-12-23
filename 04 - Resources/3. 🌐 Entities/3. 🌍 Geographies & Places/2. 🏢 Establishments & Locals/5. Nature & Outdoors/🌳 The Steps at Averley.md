---
type: outdoors
Status: "Regular"
Type: River
Activity: Swimming
Location: '[[🏙️ Averley|Averley]], on the river, below the old port wall'
Price: Free
Rating: "5"
Trails:
  - name: Mum's door to the Steps, along the quay
    difficulty: Easy
    length: 600 m
  - name: Across the river and back by the bridge
    difficulty: Not advised. See 2004.
    length: About 90 m of water, then 2 km of nettles
  - name: Towpath upstream to the weir
    difficulty: Easy
    length: 3 km
Session_Logs:
  - date: 2025-12-27
    cost: 0
    text: In with Freya at 09:10. Twenty seconds, counted fast. Then her homecoming dinner, with feeling back in most of my toes.
  - date: 2025-04-19
    cost: 0
    text: Easter. Sat on the top step with a coffee and did not go in. Nobody was there to make me.
Companions:
  - "[[Freya Nilsen]]"
Resources: []
Related_Files: []
Header_Schema:
- color: '#10b981'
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
  - National Park
  - City Park
  - Forest
  - Beach
  - Mountain
  - Lake
  - Trail
  - Garden
  - Hill
  - River
  - Nature Reserve
  - Other
  formula: ''
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: 🥾
  label: Activity
  key: Activity
  type: select
  options:
  - Walking
  - Hiking
  - Camping
  - Swimming
  - Biking
  - Relaxing
  - Mixed
  formula: ''
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: 📍
  label: Location
  key: Location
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
- color: '#10b981'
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
- color: '#10b981'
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
- color: '#10b981'
  icon: 🥾
  label: TRAILS
  key: Trails
  type: sylvics_trails
  folder: ''
  options: []
  options2: []
  width: 50%
  hideZero: false
  allowCreate: true
- color: '#10b981'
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
- color: '#10b981'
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
- color: '#10b981'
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
- color: '#10b981'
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
- color: '#10b981'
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
- color: '#10b981'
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
- color: '#10b981'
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
- color: '#10b981'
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
- color: '#10b981'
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
Dashboard_Header_Color: "#10b981"
Strip_Emojis: true
Inherit_Blueprint: ""
cssclasses:
  - sylvics-dashboard
sylvics-up: "[[0. Establishments Masterpage]]"
sylvics-fullscreen: true
Review: |-
  *Fictional place.* The old bathing place at [[🏙️ Averley]]: nine stone steps going down into the river below the port wall, an iron handrail polished by a century of wet hands, and a painted depth gauge that stops at two metres as if nothing below that were anyone's business.

  Everyone who grew up in the town learned to swim from these steps. [[Freya Nilsen]] and I spent whole summers here. The best and worst day of them is [[🕰️ Swimming the river with Freya]], the afternoon in 2004 when we swam across, found out that the other bank has no steps, and walked back barefoot through nettles.

  She lives in Toronto now and studies colder water than this for a living. When she is home at Christmas **we still go in, on 27 December, briefly.** Nobody remembers who started it. The rules are fixed: down the steps without stopping, shoulders under, count to twenty aloud, out. Towels on the rail, a flask on the wall, Mum's kitchen eight minutes away.

  On 27 December 2025 the water was the colour of slate and there was frost on the third step. Freya, who is a marine biologist and should know better, said it was *fine once you are in*. It was not. We counted to twenty at a pace that I would call brisk.

  I do not swim here in summer any more. It belongs to that one cold morning now, and to a friendship that otherwise runs on ten-minute voice notes.

  **Tips for next time**

  - **Do not stop on the steps.** Every pause is a negotiation, and the river wins.
  - Wool hat on the whole time. Freya's rule, and the one piece of science she offers.
  - Flask on the wall before going down, lid already loosened. Fingers do not work afterwards.
  - Tell Mum after, not before.
Dashboard_Prefix: OUTDOORS
Dashboard_Prefix_Color: "#6fd5b3"
syl-icon: 🌊
Resources_Urls: []
created: 2025-01-19
updated: 2025-12-28
demo: true
Favorite: true
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Establishments - Outdoors.png
Upcoming_Events: []
---

```sylvics-view
EntityDashboardHero
```
