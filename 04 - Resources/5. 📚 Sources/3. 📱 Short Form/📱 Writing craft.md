---
cssclasses:
  - sylvics-dashboard
sylvics-up: "[[📱 0. Short Form Masterpage]]"
sylvics-fullscreen: true
Dashboard_Theme: ShortForm
Cover_Alignment: Right
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Cyberpunk Neon Smartphones.png
Cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/5. 📚 Sources/3. 📱 Short Form/Writing craft Cover.jpg]]"
Title: Writing craft
Dashboard_Subtitle: ""
ShortForm_Status: 📥 Inbox
tags:
  - short-form
Favorite: false
Video_Links:
  - title: Cut the first paragraph
    link: ""
    saved: 2025-11-10
    takeaway: |-
      An editor's claim: in most drafts the first paragraph is the writer clearing her throat. Delete it and read what is left. Nine times in ten the piece now starts where it should.

      The test: does the second paragraph make sense to somebody who never saw the first? If yes, the first was for you, not for them.

      Forty seconds, an editor at a desk, generic, no name kept. Saved on a Monday evening after Edith's shopping. It is Zinsser at the length of a sneeze, and I had finished his book two days earlier, so I was primed, but the clip gave me something the book had not: a move small enough to do on a Wednesday night. Tried on three old issues before trusting it. One from the spring opened with a weather report: cut, better. One from the autumn opened by explaining what the issue would be about: cut, much better. [[📝 Issue 42 - Your backlog is a stock, not a list]], the one that travelled, was left alone, because I had rewritten that opening in June until it was the point.

      Two out of three was good enough to steal the title: [[📝 Issue 51 - Cut the first paragraph]] went out on 20 November. The draft of that issue had a first paragraph about why I was writing about first paragraphs. Noor's cut, one of her three comments, was that paragraph. She did not mention the irony and neither will I. One more line in the practice log for [[♦️ Writing clearly]].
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
syl-icon: ✍️
Dashboard_Prefix: SHORT FORM
Minimal_Setup: false
Immersive_Header: Standard
created: 2025-11-10
updated: 2025-11-20
demo: true
---

```sylvics-view
EntityDashboardHero
```
