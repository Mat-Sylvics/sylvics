---
cssclasses:
  - sylvics-dashboard
sylvics-up: "[[📱 0. Short Form Masterpage]]"
sylvics-fullscreen: true
Dashboard_Theme: ShortForm
Cover_Alignment: Right
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Cyberpunk Neon Smartphones.png
Cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/5. 📚 Sources/3. 📱 Short Form/Strength basics Cover.jpg]]"
Title: Strength basics
Dashboard_Subtitle: ""
ShortForm_Status: 🗂️ Library
tags:
  - short-form
Favorite: true
Video_Links:
  - title: The hip hinge with a broomstick
    link: ""
    saved: 2025-01-09
    takeaway: |-
      Hold a broomstick along the spine so that it touches three places: the back of the head, between the shoulder blades and the tailbone.

      Push the hips straight back as if closing a car door with them. Knees soft, shins near vertical. The stick must keep all three contacts the whole way down.

      If the stick leaves the tailbone, the lower back has rounded. If it leaves the head, the neck is craning to look in a mirror. Stop there. That depth is the hinge you own today.

      [[Bram Keller]] sent this on a Thursday with two words, 'before Friday', which is the longest message he has ever written me. A generic coaching clip, forty-odd seconds, nobody I could name. It is for my set-up on the [[🏋️ Deadlift]]: I had been squatting the bar up, hips too low and the back doing the first ten centimetres, which is how the tweak in 2023 happened, and he had watched me drift towards it again in the first week of block one. Tried it in the hall with the actual broom. On the first five attempts the stick left my tailbone at about knee height; Jonas walked past, asked nothing and moved the umbrella stand; by the tenth I could feel the hamstrings take up the load before the bar would have left the floor. On the Friday Bram watched one warm-up set and said 'boring works', which I have decided is praise. Still ten broomstick hinges before the first deadlift set, every session. It costs forty seconds and nobody at the gym has ever commented, which at Foundry is also praise.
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
syl-icon: 🏋️
Dashboard_Prefix: SHORT FORM
Minimal_Setup: false
Immersive_Header: Standard
created: 2025-01-09
updated: 2025-01-17
demo: true
---

```sylvics-view
EntityDashboardHero
```
