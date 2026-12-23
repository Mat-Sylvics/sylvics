---
type: activity
Status: Want to Go
Type: Sauna
Vibe: Adventurous
Neighborhood: "[[🏙️ Port Vellan|Port Vellan]], Northbank"
Price: 2
Rating: "3"
Highlights:
  - highlight: Fifteen minutes of heat
    notes: Caleb's account; I have only smelled the woodsmoke
  - highlight: The estuary as cold plunge
    notes: Down the slipway, in December, which is my whole objection
  - highlight: Winter Sundays with Caleb
    notes: Asked four times; I said January and he wrote it down
  - highlight: Water after the lido closes
    notes: The reason I will probably go
Session_Logs:
  - date: 2025-11-30
    cost: 0
    text: Not a visit. Walked past on the Northbank path, read the price board and stood in the woodsmoke for a minute.
  - date: 2025-12-06
    cost: 0
    text: Not a visit either. Caleb asked for the fourth time, over noodles. I said January and he wrote it down.
Companions:
  - "[[Caleb Ostrow]]"
Resources: []
Related_Files: []
Header_Schema:
  - color: "#06b6d4"
    icon: 🚦
    label: How often
    key: Status
    type: select
    options:
      - Regular
      - Want to Go
      - Visited
      - Avoid
    formula: ""
    folder: ""
    hideZero: false
    subFormula: "const f = p.Favorite === true || p.Favorite === 'true'; return f ? '<span style=\"color:#f472b6;\">♥ Favourite</span>' : '<span style=\"opacity:.35;\" title=\"Not a favourite: click to change\">♡</span>';"
    subFields:
      - key: Favorite
        label: Favourite
        type: toggle
    subTitle: Favourite
  - color: "#e5e7eb"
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
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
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
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 📍
    label: Location
    key: Neighborhood
    type: text
    options: []
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 💰
    label: Price
    key: Price
    type: price_tier
    options: []
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: ⭐
    label: Rating
    key: Rating
    type: stars
    options: []
    formula: ""
    folder: ""
    hideZero: false
    whenLabel:
      key: Status
      match: ^(Want to Go|Want to Visit|Wishlist|Planning|Bucket List)$
      label: Want it
      icon: 💭
Dashboard_Layout:
  - color: "#06b6d4"
    icon: 📋
    label: Overview
    key: ""
    type: tab_marker
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#06b6d4"
    icon: 📝
    label: MY TAKE
    key: Review
    type: textarea
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
    autoHeight: true
  - color: "#06b6d4"
    icon: 🗓️
    label: NEXT TIME
    key: Upcoming_Events
    type: sylvics_upcoming_events
    folder: ""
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
  - color: "#06b6d4"
    icon: 🗓️
    label: Log
    key: ""
    type: tab_marker
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#06b6d4"
    icon: 🗒️
    label: VISITS
    key: Session_Logs
    type: maintenance_log
    folder: ""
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
  - color: "#06b6d4"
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
  - color: "#06b6d4"
    icon: 📓
    label: IN THE JOURNAL
    key: ""
    type: journal_mentions
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    hideEmpty: true
  - color: "#06b6d4"
    icon: 🔗
    label: Links
    key: ""
    type: tab_marker
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#06b6d4"
    icon: 🎟️
    label: EVENTS
    key: ""
    type: link_table
    folder: ""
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
  - color: "#06b6d4"
    icon: 📚
    label: RESOURCES
    key: Resources
    type: resource_grid
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
    fill: true
    noStretch: true
  - color: "#06b6d4"
    icon: 🔗
    label: LINKED FROM
    key: ""
    type: linked_from
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
    hideEmpty: true
    fill: true
    groupByKind: true
  - color: "#06b6d4"
    icon: ⏹️
    label: END OF TABS
    key: ""
    type: end_tabs
    folder: ""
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
  *Fictional. A wood-fired sauna in a cabin beside [[🏋️ Estuary Lido]], open in the months when the lido is not.*

  I have not been. [[Caleb Ostrow]] goes most winter Sundays and has asked me four times. The arrangement, as he describes it: fifteen minutes in the heat, then down the slipway, because **the cold plunge is the estuary**. He explained the physics of it on the mat at Chalkline and it did not help his case.

  Reasons to go:

  - [[🪁 Lido swimming]] stops in September and I miss the water by November.
  - It would be good for a shoulder that complains after testing week.
  - Caleb will bring the flask, so at least the tea is settled.

  Reasons I have not: it is the estuary, in December.

  Rating is a guess from the outside of the cabin, which smells wonderful.

  The visit history below is honest about it: two entries, neither of them inside.
Dashboard_Prefix: ACTIVITY
Dashboard_Prefix_Color: "#69d3e5"
syl-icon: 🧖
Resources_Urls: []
created: 2025-11-30
updated: 2025-12-06
demo: true
Favorite: false
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Establishments - Activities Quay.png
Upcoming_Events:
  - text: "January, with Caleb: fifteen minutes in the heat, then the slipway. He wrote it down."
    completed: false
---

```sylvics-view
EntityDashboardHero
```
