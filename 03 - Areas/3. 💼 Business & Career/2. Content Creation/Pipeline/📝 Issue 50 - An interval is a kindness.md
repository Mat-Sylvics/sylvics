---
Cover: ""
Hook: "*It will arrive on Thursday* is a promise. *Between Wednesday and Saturday, most likely Thursday* is the truth. **The second one is not weaker. It is kinder, because somebody has to plan around it.**"
Draft: |-
  Somebody asks you when it will be ready. You say Thursday.

  You do not know that it will be Thursday. What you know is that Thursday is the middle of what could happen. It might be Wednesday if nothing goes wrong. It might be Saturday if one particular thing does. You said Thursday because a single day sounds competent and a range sounds like hedging.

  I have come to think this is exactly backwards.

  In the spring I ran a test of a change at work. It made something faster by about a fifth. That was the headline figure, and it was true. But the honest statement was that the improvement lay somewhere between roughly a tenth and three tenths, and that we could not narrow it further with the data we had. I presented it that way, expecting to be asked for the real number. Nobody asked. People simply planned for the low end and hoped for the high one, which is what I would want them to do.

  A single number hides the one thing the other person most needs: how wrong it could be. They will plan around your Thursday as if it were certain, and when Saturday comes, the cost lands on them.

  There is a second point that I only learned this week. The range for an average and the range for one case are different, and the second is always wider. On average our deliveries may be half a day late, give or take an hour. Your delivery may be two days late. The customer is always asking about their delivery.

  Is a range just a way of never being wrong? It can be. So say it in advance, and make it narrow enough to be embarrassing.

  What is the last single number you gave someone? What was the honest range?
Notes: |-
  **Fifty.** I did not make anything of the number in the issue. I made something of it at home: Jonas opened a bottle and Pallet sat on the printout.

  Built from [[💎 An interval is more honest than a point]] and [[📖 Spiegelhalter on uncertainty]]. The immediate cause was Tuesday's lecture, [[🎓 Lecture 16 - Forecasting and its intervals]], where I learned that I have been confusing two different intervals all year.

  The spring story in the draft is mine, with the figures blurred to *about a fifth, give or take a tenth*. The real ones belong to my employer.

  **Noor's three:** cut the formula (*you are showing off*), *is a range not just a way of never being wrong?*, liked the title. Her question got its own paragraph, and my honest answer is that it can be, which is why the range has to be stated in advance.

  Twenty-one replies. Several from people who give delivery dates for a living, and one from a midwife.

  **Built from**

  - [[💎 An interval is more honest than a point]]
  - [[📖 Spiegelhalter on uncertainty]]
  - [[🔤 Confidence interval]]
  - [[🧪 Report every metric with a range for a month]]

  Subscribers at send: **2,215**.
Type: content
Content_Type: 📧 Newsletter
Platform: 📰 Newsletter
Content_Pillar: 🎓 Education
Target_Audience: Anyone who gives another person a date, a forecast or a percentage
Repurposed_From: ""
Related_Projects:
  - "[[📂 Slack in the System - 2025 issues]]"
Related_Goals:
  - "[[🎯 Publish 24 issues of Slack in the System]]"
Status: ✅ Published
Publish_Date: 2025-11-06
Views: 1130
Likes: 74
Comments: 21
URL: ""
Action_Items:
  - text: Rework the lecture notes into plain words
    completed: true
  - text: Blur the figures from work
    completed: true
  - text: Draft
    completed: true
  - text: To Noor
    completed: true
  - text: Take the formula out
    completed: true
  - text: Schedule 07:30
    completed: true
  - text: Do nothing special about the number fifty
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
syl-icon: 📏
created: 2025-11-06
updated: 2025-11-09
demo: true
---

<div class="syl-aurora"></div>

```sylvics-view
EntityDashboardHero
```
