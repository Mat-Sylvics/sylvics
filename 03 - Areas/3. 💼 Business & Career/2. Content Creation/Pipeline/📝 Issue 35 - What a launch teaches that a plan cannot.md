---
Cover: ""
Hook: We launched on Tuesday at nine in the evening. By three on Wednesday morning one part of it was switched off again. **I learned more in those six hours than in the six weeks of planning before them.**
Draft: |-
  This will be short. We launched something on Tuesday night and I have not slept much since.

  It went live at nine in the evening. For two and a half hours it was perfect. Then one part of it began doing a thing nobody had predicted, in a way no test had shown, and at twenty to three in the morning we switched that part off. By quarter past three everything was calm. The rest of the launch is fine. Customers are using it today.

  I had a plan for this launch. It was a good plan, written by careful people, tested twice, rehearsed once, and examined in a meeting whose only purpose was to imagine how it would fail. The failure we got was not on the list. It lived in a detail so small that you could not see it from the plan at all. You could only see it from production, at volume, at night.

  I do not think more planning would have found it. I think that is the uncomfortable part. There is a kind of knowledge that only exists on the far side of shipping, and no amount of care on the near side will buy it.

  This is the argument for small launches, and I have made it for years without quite feeling it. A finished small thing teaches you what the world does to it. An unfinished large thing teaches you only what you imagined.

  We were lucky in one respect, and it was not luck. Weeks ago an engineer I trust insisted that the risky part be separable, so that it could be turned off without taking everything else with it. On Wednesday morning it was worth the whole quarter.

  So, two things I believe a little more than I did on Monday.

  Ship the smallest version that can teach you something, because the lesson is not available any other way.

  And before you ship, ask one question of every part: if this goes wrong at three in the morning, can I switch it off on its own?

  More in a fortnight, when I have slept. In the meantime: what did your last launch teach you that your plan could not have?
Notes: |-
  **Four hundred words, the shortest issue I have sent.** Written on Wednesday evening on about five hours of sleep across two nights, and sent anyway.

  Built from:
  - [[💎 A finished small thing teaches more than an unfinished large one]]
  - [[💎 Reality has more detail than any plan can hold]] (the note came a week later, after Priya sent me the essay about detail; the thought was already in this issue)

  The decision not to skip was the whole decision. A missed issue in February and another in March would have been a pattern.

  Sent it to Noor at ten at night with an apology. She broke her own rule and returned **one** comment instead of three: the line she liked, about three in the morning. No cut. *It is already cut.*

  Nothing in it identifies what launched or for whom. *A feature* and *a customer* are doing a lot of work.

  **Built from**

  - [[💎 A finished small thing teaches more than an unfinished large one]]
  - [[💎 Reality has more detail than any plan can hold]]
  - [[📜 Roll back auto-triage on launch night]]

  Length: **400 words**, the shortest issue of the year.
Type: content
Content_Type: 📧 Newsletter
Platform: 📰 Newsletter
Content_Pillar: 🗣️ Opinion
Target_Audience: People who have shipped something and watched part of it come back
Repurposed_From: ""
Related_Projects:
  - "[[📂 Slack in the System - 2025 issues]]"
Related_Goals:
  - "[[🎯 Publish 24 issues of Slack in the System]]"
Status: ✅ Published
Publish_Date: 2025-03-13
Views: 611
Likes: 44
Comments: 13
URL: ""
Action_Items:
  - text: Decide whether to send at all
    completed: true
  - text: Write it in one evening
    completed: true
  - text: Check for anything identifying
    completed: true
  - text: To Noor, late, with an apology
    completed: true
  - text: Sleep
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
syl-icon: 🌙
created: 2025-03-13
updated: 2025-03-16
demo: true
---

<div class="syl-aurora"></div>

```sylvics-view
EntityDashboardHero
```
