---
type: outdoors
Status: Visited
Type: Trail
Activity: Biking
Location: '[[🏙️ Port Vellan|Port Vellan]], Northbank, from the lido to the last lock'
Price: Free
Rating: "4"
Trails:
  - name: Lido to the lock, the whole path
    difficulty: Easy, flat, tarmac
    length: 11 km one way
  - name: Lido to the rowing club and back
    difficulty: Easy
    length: 9 km
  - name: "The Sunday loop: path, lock, inland lanes, home by the bridge"
    difficulty: Moderate, one real hill
    length: About 38 km
  - name: Home to the lido by the bridge
    difficulty: Easy, traffic on the bridge
    length: 4 km
Session_Logs:
  - date: 2025-10-05
    cost: 0
    text: Last loop of the year, the day after Noor's farewell. The chain was complaining. It went to Tobias the following Saturday.
  - date: 2025-08-17
    cost: 0
    text: No ride. Brannock for lunch. Logged because Jonas went alone and came back smug.
  - date: 2025-05-29
    cost: 0
    text: Ascension Day. The whole path and inland, with Jonas. Tailwind out, headwind home.
  - date: 2025-05-11
    cost: 0
    text: First Sunday loop after the spring service. Brakes that work are a different sport.
Companions:
  - "[[Jonas Reuter]]"
Resources:
- '[[🏛️ Estuary Light]]'
- '[[🏡 Flat viewed in Northbank]]'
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
  *Fictional place.* **Eleven flat kilometres** of tarmac along the north bank of the estuary, from the lido to the lock where the canal comes in. It was a railway once, so there are no hills, no cars and no excuses.

  It is the start of every Sunday loop. [[🪁 Cycling]] for me is mostly the commute from April to October, but on a dry Sunday [[Jonas Reuter]] and I cross the bridge, pick the path up at the lido and decide at the lock whether to turn round or carry on inland. He always wants to carry on. I usually want lunch.

  I ride an eight-year-old city bike with a basket. He rides something lighter and has, on at least four occasions this year, set off without lights for a ride that ended after dark.

  The best one of 2025 was **Ascension Day, 29 May**: the whole path and then some, the first properly long ride since the finger, with the left hand resting open on the bar the way Ilse had shown me. Wind behind us going out. We paid for that coming back.

  It is not beautiful, exactly. It is long and level and beside water, and after a week of meetings that is close enough.

  **Tips for next time**

  - **Check the wind before choosing a direction.** Out into it, home with it. We have this the wrong way round about half the time.
  - Dog walkers own the first two kilometres until ten. Bell, patience.
  - The kiosk at the rowing club does a cheese roll that has saved a marriage we do not have.
  - Put the spare lights in his pannier on Saturday night. He will not.
Dashboard_Prefix: OUTDOORS
Dashboard_Prefix_Color: "#6fd5b3"
syl-icon: 🚴
Resources_Urls: []
created: 2025-05-11
updated: 2025-10-05
demo: true
Favorite: false
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Establishments - Outdoors.png
Upcoming_Events: []
---

```sylvics-view
EntityDashboardHero
```
