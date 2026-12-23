---
cssclasses:
  - sylvics-dashboard
sylvics-up: "[[📱 0. Short Form Masterpage]]"
sylvics-fullscreen: true
Dashboard_Theme: ShortForm
Cover_Alignment: Right
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Cyberpunk Neon Smartphones.png
Cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/5. 📚 Sources/3. 📱 Short Form/Kitchen skills Cover.jpg]]"
Title: Kitchen skills
Dashboard_Subtitle: ""
ShortForm_Status: 🗂️ Library
tags:
  - short-form
Favorite: false
Video_Links:
  - title: Braising leeks properly
    link: ""
    saved: 2025-02-02
    takeaway: |-
      Trim, halve lengthwise and wash between the layers, because that is where the grit lives. Lay them cut side down in butter and oil and leave them alone until that side is properly golden.

      Stock to come halfway up, a lid, low heat. The chef says twenty-five minutes. Finish with the lid off so the liquid tightens, then lemon.

      A generic chef's clip, about a minute. Rating: fine. The method is right and the clock is wrong. Made on [[2025-02-02-Sunday]], when Jonas gave up the Sunday stove for the afternoon, and it became [[🥘 Braised leeks with white beans]]. Twenty-five minutes gave me leeks that were golden, handsome and squeaking. A knife should go through a braised leek like it is not there. Real braising time in my pan: forty minutes, and thick ones need a little more.

      Emil had said the same thing in January, in five words, and I had not listened because he was not a video. Colour is not cooked. Kept for the first step, which I had always rushed: the cut side down, and hands off.
  - title: Dicing an onion without tears or drama
    link: ""
    saved: 2025-03-18
    takeaway: |-
      Halve the onion through the root and leave the root on. It is the hinge that holds the layers together while you cut. Cut lengthwise towards the root without going through it, then across. The dice falls off the board already made. The chef skips the horizontal cuts and says the layers do that job for you.

      Tears come from crushed cells. A sharp knife and a slicing stroke crush fewer of them than a blunt knife pushed straight down. The drama, he says, is always the knife.

      A generic chef's clip, under a minute, saved on a Tuesday evening because I had just cried over a dal with my left hand taped and wanted somebody to blame. I showed it to [[Emil Reuter]] at the counter the following week, expecting approval. He watched eleven seconds and said the grip is wrong. The chef in the clip holds the knife by the handle with a finger laid along the top of the blade, which looks precise and steers like a shopping trolley. Emil's version: pinch the blade itself between thumb and the side of the forefinger, just in front of the handle, and wrap the other three fingers round, so that the knife becomes part of the hand. The other hand is a claw, knuckles forward, fingertips tucked. The clip gets that right, he allowed.

      Then he made me do six onions. One sentence of explanation and then the work, as usual. The cutting pattern from the clip is still the one I use for [[🪁 Cooking]] on weeknights; the grip is Emil's. And the point about sharpness sent me to the job I had been putting off: [[🔄 Sharpen the kitchen knives]]. Fewer tears since. Not none.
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
syl-icon: 🍳
Dashboard_Prefix: SHORT FORM
Minimal_Setup: false
Immersive_Header: Standard
created: 2025-02-02
updated: 2025-04-27
demo: true
---

```sylvics-view
EntityDashboardHero
```
