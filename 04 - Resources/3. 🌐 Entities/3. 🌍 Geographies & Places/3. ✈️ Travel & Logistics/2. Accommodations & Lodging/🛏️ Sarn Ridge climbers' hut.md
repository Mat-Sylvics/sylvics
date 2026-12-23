---
type: accommodation
Status: Stayed
Type: Cabin
Location: '[[🏞️ Sarn Ridge|Sarn Ridge]], below the edge'
Rating: "4"
Review: '*Fictional, like the ridge it sits under.* The bunk hut below the edge at [[🏞️ Sarn Ridge]], one night, 20 to 21 September, for [[✈️ Sarn Ridge climbing weekend]].


  **Sixteen beds, one stove, bring earplugs.**


  It is a stone building with a slate roof, one long room downstairs and two bunk rooms above it, eight beds in each. We were eight and had one room to ourselves; the other held a university club who were asleep by nine and gone by six, which I respect and do not wish to copy.


  - The stove is the whole heating system. Whoever sits nearest becomes responsible for it, which on Saturday was Caleb, who fed it like an experiment.

  - Dinner for eight came out of two pans and a kettle. It was pasta. Dario named it.

  - The mattresses are thin, the blankets are wool, and I slept nine hours with my hands smelling of sandstone.

  - Somebody in our room snores. A vote was not held.


  What to pack is in [[Climbing weekend kit list]], annotated the night after. The earplugs line is underlined twice.'
Logistics:
  - fact: Night
    value: Saturday 20 September 2025
  - fact: Cost
    value: 28 euros a bunk, plus 20 for my share of the food
  - fact: Booked by
    value: Dario Conti, for the Chalkline group
  - fact: Parking
    value: A lay-by five minutes down the track
  - fact: To the rock
    value: Ten minutes uphill to the Lower Tier
  - fact: Water
    value: One tap outside; it is cold and it is fine
  - fact: Leave it
    value: Swept, stove out, logs replaced from the store
Amenities:
  - name: Bunks
    status: 16, in two rooms
  - name: Stove
    status: One, wood
  - name: Kitchen
    status: Two gas rings, big pans, a kettle
  - name: Showers
    status: "No"
  - name: Toilet
    status: Outside, composting, a torch on a nail
  - name: Electricity
    status: Lights only, no sockets
  - name: Phone signal
    status: On the top of the edge, not below it
Resources:
- '[[🌳 Lower Tier at Sarn Ridge]]'
Related_Files: []
Gallery:
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/3. ✈️ Travel & Logistics/2. Accommodations & Lodging/Sarn Ridge climbers' hut - Photo 1.jpg
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/3. ✈️ Travel & Logistics/2. Accommodations & Lodging/Sarn Ridge climbers' hut - Photo 2.jpg
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/3. ✈️ Travel & Logistics/2. Accommodations & Lodging/Sarn Ridge climbers' hut - Photo 3.jpg
Header_Schema:
- color: '#f43f5e'
  icon: 🚦
  label: Status
  key: Status
  type: select
  options:
  - Planning
  - Booked
  - Staying
  - Stayed
  - Cancelled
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
  - Hotel
  - Guest House
  - Rented flat
  - Hostel
  - Cabin
  - Friend's place
  - Resort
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
  icon: ⭐
  label: Rating
  key: Rating
  type: stars
  options: []
  formula: ''
  folder: ''
  hideZero: false
Dashboard_Layout:
- color: '#f43f5e'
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
- color: '#f43f5e'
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
- color: '#f43f5e'
  icon: 🧳
  label: LOGISTICS
  key: Logistics
  type: sylvics_logistics
  folder: ''
  options: []
  options2: []
  width: 50%
  hideZero: false
  allowCreate: true
- color: '#f43f5e'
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
- color: '#f43f5e'
  icon: 🧾
  label: Details
  key: ''
  type: tab_marker
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#f43f5e'
  icon: 🛎️
  label: AMENITIES
  key: Amenities
  type: sylvics_amenities
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#f43f5e'
  icon: 📷
  label: PHOTOS
  key: Gallery
  type: gallery
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#f43f5e'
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
- color: '#f43f5e'
  icon: ✈️
  label: TRIPS
  key: ''
  type: link_table
  folder: ''
  options:
  - in=04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/3. ✈️ Travel & Logistics/1. Travels
  - skip=Masterpage
  - direction=in
  - column=Trip:file
  - column=Status:Status
  - column=Purpose:Purpose
  - column=Departure:Departure
  - sort=Departure
  - order=desc
  - limit=20
  - empty=No trip links this place yet.
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#f43f5e'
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
- color: '#f43f5e'
  icon: 📚
  label: RESOURCES
  key: Resources
  type: resource_grid
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
  noStretch: true
  fill: true
- color: '#f43f5e'
  icon: 🔗
  label: LINKED FROM
  key: ''
  type: linked_from
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
  notInText: true
  hideEmpty: true
  fill: true
- color: '#f43f5e'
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
Dashboard_Header_Color: "#f43f5e"
Strip_Emojis: true
Inherit_Blueprint: ""
cssclasses:
  - sylvics-dashboard
sylvics-fullscreen: true
tags:
  - accommodation
  - lodging
sylvics-up: "[[0. Travel Masterpage]]"
Dashboard_Prefix: ACCOMMODATION
Dashboard_Prefix_Color: "#fda4af"
syl-icon: 🛖
Resources_Urls: []
created: 2025-09-20
updated: 2025-09-22
demo: true
Upcoming_Events:
- text: Earplugs, and a spare pair for whoever forgot
  completed: false
- text: A head torch for the walk to the toilet
  completed: false
- text: A sleeping-bag liner; the blankets are honest wool
  completed: false
- text: A second pair of socks
  completed: false
- text: Skin balm for Sunday's hands
  completed: false
---

```sylvics-view
EntityDashboardHero
```
