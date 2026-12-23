---
cssclasses:
  - sylvics-dashboard
sylvics-up: "[[📱 0. Short Form Masterpage]]"
sylvics-fullscreen: true
Dashboard_Theme: ShortForm
Cover_Alignment: Right
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Cyberpunk Neon Smartphones.png
Cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/5. 📚 Sources/3. 📱 Short Form/Climbing technique Cover.jpg]]"
Title: Climbing technique
Dashboard_Subtitle: ""
ShortForm_Status: ⏳ Consuming
tags:
  - short-form
Favorite: true
Video_Links:
  - title: How a finger pulley works
    link: ""
    saved: 2025-03-21
    takeaway: |-
      The tendons that bend a finger run along the bone on the palm side. Pulleys are bands of tissue that hold them down against the bone, like the rings along a fishing rod holding the line close to the rod. There are five ring-shaped pulleys on each finger, numbered from the palm outwards. A2 sits at the base of the finger and takes much of the strain.

      In a full crimp the finger is bent sharply at the middle joint and the tendon tries to pull straight across the bend, like a bowstring. The pulley is what stops it. That is why crimps are where pulleys get hurt, and why an open hand loads them far less. A strain is the band stretched or partly torn. A rupture is the band gone, and the tendon lifts visibly away from the bone. Hers, the clip is careful to say, is not a diagnosis you can make from a video.

      [[Ilse Verhoeven]] sent this an hour after the appointment, so that I could explain it to people who ask. She had already explained it to me with a rubber band looped over a pencil, which was better, but I cannot carry Ilse around. Generic clip from a physiotherapist who treats climbers, no name kept. The verdict that morning: [[🩹 2025-03-15 - Left ring finger A2 pulley strain]], mild, no rupture. Six weeks without crimping and months before full load.

      What the fishing rod did for me: it turned 'my finger is broken' into 'one ring on the rod is frayed', a much smaller sentence. It explained the pop, which was the band and not the bone. And it explained the plan before I had read it: open hand, slabs and slow loading are all ways of keeping the line from snapping straight while the ring mends. Watched four times on the first day. I showed it to Jonas, who said it was a detailing problem, and to Caleb, who wanted to know the force on the ring and has been told to ask Ilse. On 12 September, discharged, I watched it once more on the tram home, for old times' sake. It is a strange thing to be fond of.
  - title: Trusting your feet on a slab
    link: ""
    saved: 2025-04-05
    takeaway: |-
      On a slab the wall leans away from you, so your weight belongs over your feet, not on your hands. Hips out from the wall, heels low. Leaning in feels safe and is what makes the shoe slide. Rubber grips by pressure: the more of your weight you commit to a foot, the better it sticks, which is the opposite of what the fear suggests.

      Watch the foot until it has landed, place it once and do not adjust it. Small steps, quiet feet. Hands are for balance and nothing else.

      Generic coaching clip, no name kept. Saved the day the desk came up three floors, for the months of no crimping under [[🦾 Finger pulley return protocol]]. If I am only allowed open hands, I may as well learn to stand up. It turned into [[🏋️ Saturday bouldering - slabs and open hands]], which was most of my [[🪁 Bouldering]] for half the year. [[Caleb Ostrow]] has the clip too, and opinions about it.

      Drills I took from it. Done: silent feet, a whole circuit without a shoe making a sound on the wall. Done: one touch, each foot placed once with no re-setting, for ten problems. Done: palms only on the green slab, no fingers closing on anything. Not yet: the grey slab in the corner, the one Dario named after a pasta shape, without touching the arête.
  - title: A five-minute finger warm-up
    link: ""
    saved: 2025-08-30
    takeaway: |-
      Fingers are warmed by blood and by gradually rising load, in that order. Five minutes: first move them, then glide the tendons, then pull gently, and only then touch a small hold. The pulls are done open-handed on a big edge with feet on the floor, taking a little more weight each time. Nothing should feel like effort. If it does, that was the session's first hard move and it came too early.

      The five minutes as I do them. Minute 1: wrist circles both ways, then shake the hands out and flick the fingers open twenty times. Minute 2: tendon glides, slowly: straight hand, hook, full fist, tabletop, flat fist, ten rounds. Minute 3: band opens, thumb and fingers spreading against the elastic, two sets of fifteen. Minutes 4 and 5: open-hand pulls on the biggest edge of the board, feet on the ground, five pulls at roughly a quarter, a half and three quarters of body weight.

      Generic clip from a physiotherapist who treats climbers. No name kept. Saved on the bus back to Ljubljana, with two weeks of rehabilitation still to go and [[📂 First outdoor climbing weekend at Sarn Ridge]] three weeks off. I wanted something to do after discharge that was not nothing. It overlaps on purpose with what Ilse had me doing in [[🏋️ Finger rehabilitation, ten minutes]]: the band opens are the same exercise. I showed her the clip at the last appointment. She approved it, removed one thing I had added myself and said the rehabilitation ends but the warm-up does not.

      From September it has been bolted on to the end of my [[Warm-up sequence]] on climbing days, so the order is: the usual eight minutes for the body, then these five for the hands, then the easiest circuit in the building. Done at Sarn Ridge on both mornings, on the edge of the hut's door frame, with cold hands and an audience. Done before the session on 6 December. I am not saying it is why. I am saying I did it. Skipped once, in October, in a hurry. The finger said nothing, and I did not enjoy finding out.
Header_Schema:
  - color: "#ec4899"
    icon: 🚦
    label: Status
    key: ShortForm_Status
    type: select
    options:
      - 📥 Inbox
      - ⏳ Consuming
      - 🗂️ Library
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 🎞️
    label: Clips
    key: Clips_Count
    type: formula
    options: []
    folder: ""
    hideZero: false
    formula: "const raw = p.Video_Links; const v = (Array.isArray(raw) ? raw : raw && Array.isArray(raw.values) ? raw.values : []).filter(x => x && typeof x === 'object'); return v.length === 1 ? '1 clip' : v.length + ' clips';"
  - color: "#e5e7eb"
    icon: 🗓️
    label: Last Saved
    key: Clips_Last_Saved
    type: formula
    options: []
    folder: ""
    hideZero: false
    formula: "const raw = p.Video_Links; const v = (Array.isArray(raw) ? raw : raw && Array.isArray(raw.values) ? raw.values : []).filter(x => x && typeof x === 'object'); const d = v.map(x => String(x.saved || '').slice(0, 10)).filter(s => /^\\d{4}-\\d\\d-\\d\\d$/.test(s)).sort().pop(); return d ? window.moment(d).format('D MMM YYYY') : '--';"
  - color: "#e5e7eb"
    icon: ❤️
    label: Favorite
    key: Favorite
    type: favorite
    options: []
    formula: ""
    folder: ""
    hideZero: false
Dashboard_Layout:
  - color: "#ec4899"
    icon: 🎞️
    label: CLIPS
    key: Video_Links
    type: video_links
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#ec4899"
    icon: 🔗
    label: LINKED FROM
    key: ""
    type: linked_from
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    notInText: true
syl-icon: 🧗
Dashboard_Prefix: SHORT FORM
Minimal_Setup: false
Immersive_Header: Standard
created: 2025-03-21
updated: 2025-12-06
demo: true
---

```sylvics-view
EntityDashboardHero
```
