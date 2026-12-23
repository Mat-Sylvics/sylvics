---
type: outdoors
Status: "Regular"
Type: Mountain
Activity: Mixed
Location: Sarn Ridge, the first sector from the car park
Price: Free
Rating: "5"
Trails:
  - name: Approach from the car park, over the stile
    difficulty: Easy, ten minutes uphill
    length: 700 m
  - name: The beginners' block, left arête
    difficulty: The easiest thing here. Enough.
    length: 4 m
  - name: Birch slab
    difficulty: A grade or two under my indoor level, harder than that sounds
    length: 5 m
  - name: The traverse along the foot of the tier
    difficulty: Easy moves, tired forearms
    length: 30 m sideways
Session_Logs:
  - date: 2025-09-21
    cost: 0
    text: Three more routes. Pavel on reading sandstone. Slept the whole drive home.
  - date: 2025-09-20
    cost: 0
    text: All day on the Lower Tier. First route on sandstone. Hut dinner for eight, asleep by ten.
Companions:
  - "[[Caleb Ostrow]]"
  - "[[Hana Kobayashi]]"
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
  *Fictional place.* The lowest and friendliest sector of [[🏞️ Sarn Ridge]]: a band of rounded sandstone blocks four to six metres high, strung along the foot of the main edge, with **flat grass landings** and birch trees close enough to hang a jacket on. Everything serious at Sarn is above it. Everyone starts here.

  It is where our group of eight from Chalkline began on Saturday 20 September, the first morning of [[✈️ Sarn Ridge climbing weekend]]. Hana Kobayashi had drawn the approach in chalk on a mat at the intro evening and it was exactly as drawn: car park, stile, ten minutes uphill, and then rock that nobody had bolted colour-coded holds onto.

  Dario Conti put the pads down under the easiest block and said to climb it badly first. I did. Then I climbed it less badly, topped out onto heather, and stood up on real rock for the first time, on a grade I would be embarrassed by indoors. It was the best climb of my year.

  What I learned on these blocks, in order:

  1. **Sandstone has no holds, only suggestions.** Indoors a hold is a decision someone made for you.
  2. Six months of slabs with a taped finger were the right training for this and I had not known it. Feet. It is all feet.
  3. The finger, discharged eight days earlier, did not say a word.
  4. Topping out is a separate skill from climbing, and an undignified one.

  On the Sunday we came back for three more, and Pavel Dvořák, who instructs here, spent twenty minutes showing us how to read the rock: where it is polished, where it is sandy, and why you leave it alone when it is wet.
Dashboard_Prefix: OUTDOORS
Dashboard_Prefix_Color: "#6fd5b3"
syl-icon: 🪨
Resources_Urls: []
created: 2025-09-21
updated: 2025-09-28
demo: true
Favorite: true
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Establishments - Outdoors.png
Upcoming_Events: []
---

```sylvics-view
EntityDashboardHero
```
