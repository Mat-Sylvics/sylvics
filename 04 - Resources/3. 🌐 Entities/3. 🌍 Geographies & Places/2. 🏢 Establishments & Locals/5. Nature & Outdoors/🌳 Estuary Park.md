---
type: outdoors
Status: "Regular"
Type: City Park
Activity: Walking
Location: '[[🏙️ Port Vellan|Port Vellan]], Fennick riverside'
Price: Free
Rating: "5"
Trails:
- name: 'The morning loop: west gate, sea wall, east gate, plane trees'
  difficulty: Easy, flat
  length: 2.1 km, 26 minutes at my pace; seven minutes from the flat to the west gate
- name: Reed bed boardwalk
  difficulty: Easy, slippery after rain
  length: 400 m
- name: Sea wall to the ferry landing and back
  difficulty: Easy, exposed to the wind
  length: 5 km
- name: Pull-up bars detour
  difficulty: Depends on the month
  length: One set
Session_Logs:
- date: 2025-12-31
  cost: 0
  text: Last loop of the year. Frost, a red sun.
- date: 2025-08-02
  cost: 0
  text: On the wall at seven with the binoculars. Curlew or whimbrel. Did not know.
- date: 2025-07-26
  cost: 0
  text: An hour on the wall looking at birds I could not name. The first good hour in three weeks.
- date: 2025-07-10
  cost: 0
  text: 05:30 to beat the heat. A fox by the reed bed, unbothered.
- date: 2025-02-24
  cost: 0
  text: First loop after the bad fortnight. Started the walk-first experiment.
- date: 2025-01-01
  cost: 0
  text: New Year's Day with Jonas, in thin sun, at the pace of two people who went to bed at two.
Companions:
- '[[Jonas Reuter]]'
Resources:
- '[[🪷 Walking without headphones]]'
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
Review: '*Fictional place.* The long riverside park between Fennick and the water: a sea wall, a strip of plane trees, a reed bed with a boardwalk through it, and a view across the [[🏞️ Vell Estuary]] to the cranes on the south bank. Flat, windy, and different every single morning, which is the only reason a person can walk the same 2.1 kilometres three hundred times a year.


  This is where [[🔹 Walk before screens]] happens. Out of the door at about 06:20, down Lindgate Street, in at the west gate, along the wall with the water on my left, back through the trees. **No phone until I am home.** I did it on 300 days of 365 in 2025, and the days I wrote anything worth keeping were nearly all among the 300.


  The reasoning, such as it is, lives in [[⚕️ Morning light walk]]. The honest version is shorter: on the wall my head sorts itself out without my help, and at a screen it does not.


  **What the park was, month by month**


  - *January.* Dark the whole way round. Thin sun on New Year''s Day, with Jonas, slowly.

  - *February.* I stopped walking in the week of the 10th and it showed within three days. Started again properly on the 24th, as an experiment with a four-week end date. It never ended.

  - *March.* The first morning the estuary smelt of mud and diesel again. That is spring here.

  - *July.* Thirty-three degrees by nine. I walked at half past five and saw a fox.

  - *26 July.* Edith''s binoculars, an hour on the wall, and the beginning of [[🪁 Birdwatching on the estuary]]. I had walked past those birds about a thousand times.

  - *3 August.* The thought that the loop deserved [[🔍 A hand-drawn map of the morning walk]]. Jonas offered to draw the base, to scale, naturally.

  - *December.* Frost on the pull-up bars by the east gate. Seven, on the last morning.


  > [!note]

  > The loop is 2.1 km whether or not the day deserves it. When it is truly too much there is [[🌳 Fennick Common]], and that counts.


  **Tips for next time**


  - **Shoes by the door, phone in the hall.** If I pick the phone up to check the weather, the walk is over before it starts.

  - Clockwise. The wind is behind me on the wall and the trees break it on the way home.

  - High tide covers the lower path by the reed bed about twice a month. The boardwalk stays dry.

  - Gloves from November, for the bars.

  - Do not solve anything on purpose. It works better.'
Dashboard_Prefix: OUTDOORS
Dashboard_Prefix_Color: "#6fd5b3"
syl-icon: 🌅
Resources_Urls: []
created: 2025-01-01
updated: 2025-12-31
demo: true
Favorite: true
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Establishments - Outdoors.png
Upcoming_Events: []
---

```sylvics-view
EntityDashboardHero
```
