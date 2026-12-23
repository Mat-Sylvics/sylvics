---
Cover: ""
Hook: A thermostat senses, compares and adjusts. So does a weekly review. **The difference is that mine reads the temperature once every seven days, and then I wonder why the room is always too hot or too cold.**
Draft: |-
  ROUGH OPENING ONLY. The rest is still the five bullets in the notes.

  There is a thermostat in our hallway that I have never thought about. It reads the temperature, compares it with the number on the dial and switches the heating on or off. Sense, compare, adjust. It does this all day and it is never surprised.

  On Sundays I do the same thing, more slowly and with more feeling. I collect what happened in the week. I hold it against what I said would happen. I change one thing. Then I close the notebook and do not look again for seven days.

  That last part is the part I want to write about. A thermostat that read the room once a week would be a bad thermostat. The house would be too hot by Tuesday and too cold by Friday, and every Sunday it would react sensibly to a reading that was already out of date.

  My review is that thermostat. The question is not whether a week is too slow. It is which mistakes a week is the right speed for.

  [story from work goes here, names removed: still missing]

  [then: two loops, a small fast one and a large slow one]
Notes: |-
  **Outline stage. Five bullets and one rough opening, which is in the draft box and is not an issue yet.**

  From [[🔍 The weekly review as a control loop]], which arrived on a Sunday in March while I was doing the review itself, [[🧭 Weekly review in four steps]], and noticed that the four steps are a feedback loop with the labels filed off.

  Built from [[💎 Delays make a sensible reaction look like the wrong one]]. A review that happens weekly has a one-week delay built in, and every correction I make is a response to last week.

  **The five bullets**

  1. **Sense, compare, adjust.** Any control loop has three parts. Collect is sensing. Compare with the plan is comparing. Change one thing is adjusting. *Name one pattern* is the part a thermostat cannot do.
  2. **The delay is the design.** Weekly means I steer by a reading that is up to seven days old. In a calm week that is fine. In February it was like driving by looking in the mirror.
  3. **Over-correction.** A bad week, a big change, a worse week. The shower from issue 32. This is why the script says change *one* thing.
  4. **What a faster loop costs.** A daily review would react sooner and would also react to noise. One bad Tuesday is not a pattern. There is a reason the loop is slow.
  5. **So: two loops.** A fast, small one (tomorrow's first task, written on a card each evening) and a slow, larger one (Sunday). Different delays for different sizes of error.

  > [!question] Why it is still an outline
  > I do not have the work story. Every issue needs one with the names removed, and all my examples here are about me. Sprint retrospectives are the obvious candidate and I have not found the non-obvious thing to say about them.

  *Looked at again on 14 December while building the year index. Still good. Pencilled for February.*
Type: content
Content_Type: 📧 Newsletter
Platform: 📰 Newsletter
Content_Pillar: 🎓 Education
Target_Audience: People who run a weekly review, or a fortnightly retrospective, and suspect they keep correcting last week's problem
Repurposed_From: The idea note written during a Sunday review in March. Bullet three borrows the shower from issue 32.
Related_Projects:
  - "[[📂 Slack in the System - 2025 issues]]"
Related_Goals:
  - "[[🎯 Publish 24 issues of Slack in the System]]"
Status: ✍️ Drafting
Publish_Date: 2026-02-05
Views: 0
Likes: 0
Comments: 0
URL: ""
Action_Items:
  - text: Write the idea down before the review ends
    completed: true
  - text: Five bullets
    completed: true
  - text: Find a story from work that is not about me
    completed: false
  - text: Check whether issue 32 already said most of this
    completed: true
  - text: Draft
    completed: false
tags:
  - content
  - creator
Header_Schema:
  - color: '#0aaef5'
    icon: 🚦
    label: Status
    key: Status
    type: select
    options:
      - 💡 Idea
      - ✍️ Drafting
      - 🔍 Editing
      - 📅 Scheduled
      - ✅ Published
    formula: ''
  - color: '#e5e7eb'
    icon: 📍
    label: Where
    key: Platform
    type: select
    options:
      - 📰 Newsletter
      - 🖋️ Guest essay
      - 🎤 Talk
      - 📝 Blog
      - 💼 LinkedIn
      - 🐦 Twitter/X
      - 🧵 Threads
      - 🎥 YouTube
      - 📷 Instagram
      - 🎵 TikTok
      - 📘 Facebook
    formula: ''
  - color: '#e5e7eb'
    icon: 🏛️
    label: Pillar
    key: Content_Pillar
    type: select
    options:
      - 🎓 Education
      - 🚀 Personal Brand
      - 💡 Industry Insight
      - 🎭 Entertainment
      - 📢 Promotion
      - 🗣️ Opinion
    formula: ''
  - color: '#e5e7eb'
    icon: 📅
    label: Date
    key: ''
    type: formula
    options: []
    formula: 'const s = String(p.Publish_Date && p.Publish_Date.toISODate ? p.Publish_Date.toISODate() : (p.Publish_Date || '''')).slice(0, 10); const m = window.moment; return /^\d{4}-\d{2}-\d{2}$/.test(s) && m ? m(s, ''YYYY-MM-DD'').format(''D MMMM YYYY'') : ''--'';'
    subFormula: 'const s = String(p.Publish_Date && p.Publish_Date.toISODate ? p.Publish_Date.toISODate() : (p.Publish_Date || '''')).slice(0, 10); const m = window.moment; if (!/^\d{4}-\d{2}-\d{2}$/.test(s) || !m) return ''''; const st = String(p.Status || ''''); const pl = String(p.Platform || ''''); const w = /publish/i.test(st) ? (/newsletter/i.test(pl) ? ''Sent'' : /talk/i.test(pl) ? ''Given'' : ''Published'') : /schedul/i.test(st) ? ''Scheduled'' : ''Planned''; return w + '' · '' + m(s, ''YYYY-MM-DD'').format(''dddd'');'
  - color: '#e5e7eb'
    icon: 🤝
    label: For
    key: ''
    type: formula
    options: []
    formula: 'const L = [].concat(p.Linked_Client || []).map((x) => String(x && x.path ? x.path : x || '''').replace(/^!?\[\[|\]\]$/g, '''').split(''|'')[0]).filter(Boolean); const F = L.map((n) => app.metadataCache.getFirstLinkpathDest(n, '''')).filter(Boolean); if (!F.length) return ''--''; return { html: F.map((f) => f.basename.replace(/^[^\p{L}\p{N}]+/u, '''').split('' - '')[0]).join('', ''), link: F[0].path };'
    hideEmpty: true
Dashboard_Layout:
  - color: '#0aaef5'
    icon: 🪝
    label: HOOK
    key: Hook
    type: textarea
    folder: ''
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    autoHeight: true
    plainFrame: true
  - color: '#0aaef5'
    icon: 📝
    label: NOTES
    key: Notes
    type: textarea
    folder: ''
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    autoHeight: true
    plainFrame: true
  - color: '#0aaef5'
    icon: ☑️
    label: STEPS
    key: Action_Items
    type: action_items
    folder: ''
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
    foldDone: true
    itemName: STEP
    itemNames: steps
    flush: true
  - color: '#0aaef5'
    icon: 📊
    label: HOW IT LANDED
    key: ''
    type: content_metrics
    folder: ''
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: '#0aaef5'
    icon: ✍️
    label: DRAFT
    key: Draft
    type: content_draft
    folder: ''
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: '#0aaef5'
    icon: 🎯
    label: GOAL
    key: Related_Goals
    type: link_list
    folder: 02 - Planning/2. ♟️ Strategy/1. 🎯 Goals
    options: []
    options2: []
    width: 50%
    hideZero: true
    allowCreate: true
  - color: '#0aaef5'
    icon: 📂
    label: PROJECT
    key: Related_Projects
    type: link_list
    folder: 02 - Planning/3. 🚀 Execution/1. 📂 Projects
    options: []
    options2: []
    width: 50%
    hideZero: true
    allowCreate: true
  - color: '#0aaef5'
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
    slimEmpty: true
cssclasses:
  - cards
  - dashboard
  - sylvics-dashboard
  - transparent-bg
sylvics-up: "[[2. Content Engine]]"
sylvics-fullscreen: true
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Dashboard_Header_Color: "#0aaef5"
Dashboard_Prefix: CONTENT
Dashboard_Prefix_Color: "#7dd3fc"
syl-icon: 🔄
created: 2025-03-02
updated: 2025-12-14
demo: true
---

<div class="syl-aurora"></div>

```sylvics-view
EntityDashboardHero
```
