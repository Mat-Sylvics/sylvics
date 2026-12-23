---
Cover: ""
Hook: We sent the dispatcher everything we knew, the moment we knew it. She wanted five things at seven in the morning. **The person downstream knows what they need. Stop pushing and let them pull.**
Draft: |-
  Earlier this year I spent a morning standing behind someone whose job is to notice when freight goes wrong. My product was on her second screen. It was showing her, faithfully and in real time, everything it knew.

  She was not looking at it. She was looking at a handwritten list of five things.

  I asked about the list. She said she made it at seven each morning, from our screen, and then worked from the paper. What we had built was a firehose. What she needed was a glass of water at a particular time.

  There is a famous production system, developed in a Japanese car plant in the decades after the war, whose central trick is embarrassingly simple. Do not make a part because you are able to make it. Make it because the next step in the line has asked for it. The engineer who designed the system said he took the idea from descriptions of American supermarkets, where the shelf is refilled only when a customer has taken something off it.

  The reasoning is about knowledge. The upstream step knows what it can produce. The downstream step knows what is actually needed. When upstream decides, you get piles. When downstream decides, you get flow.

  Most software pushes. We alert because we detected. We report because we have the data. We notify because the event occurred. Each of those is the upstream step deciding.

  So the question I now ask of anything I am about to send to a user is not whether it is accurate. It is: who asked for this, in what quantity, and when?

  What does your product push at people that they would rather come and collect?
Notes: |-
  Built from [[💎 Pull beats push when the downstream step knows more]] and [[📖 Ohno on waste and pull]].

  The work story is the oldest one I have this year: a morning on a dispatch floor in February, a list far too long to use, and the idea that came out of it, [[🔍 Exceptions digest by e-mail]]. In the issue it is *a customer*, *a planner* and *a long list*. No numbers.

  **Subject line.** An early outing for [[Subject line shortlist prompt]]. I gave it the finished draft and asked for ten. Nine were what you would expect. I took the tenth, changed four of its five words, and ended up with the title I had started with. I will keep using it: being offered nine bad ones is a fast way to find out what I think.

  - Noor, from a train: cut the supermarket paragraph by half, *is pull just a nicer word for self-service?*, liked the last question.
  - Sent a week before leave. No issue on the 28th, on purpose, and I said so in the footer.

  **Read alongside**

  - [[📕 Toyota Production System]]
  - [[🧩 Pull systems]]
  - [[🔤 Kanban]]
  - [[🔍 Exceptions digest by e-mail]]
Type: content
Content_Type: 📧 Newsletter
Platform: 📰 Newsletter
Content_Pillar: 💡 Industry Insight
Target_Audience: People who build notifications, digests, reports and other things nobody asked for
Repurposed_From: ""
Related_Projects:
  - "[[📂 Slack in the System - 2025 issues]]"
Related_Goals:
  - "[[🎯 Publish 24 issues of Slack in the System]]"
Status: ✅ Published
Publish_Date: 2025-08-14
Views: 910
Likes: 49
Comments: 11
URL: ""
Action_Items:
  - text: Pick the notes
    completed: true
  - text: Draft
    completed: true
  - text: "Run [[Subject line shortlist prompt]] on the finished draft"
    completed: true
  - text: To Noor
    completed: true
  - text: "Footer: no issue on 28 August, back on 11 September"
    completed: true
  - text: Schedule 07:30
    completed: true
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
syl-icon: 🧲
created: 2025-08-14
updated: 2025-08-17
demo: true
---

<div class="syl-aurora"></div>

```sylvics-view
EntityDashboardHero
```
