---
Cover: ""
Hook: Every team in the building hit its numbers. The company shipped less than last year. **Both of those are true, and the first one caused the second.**
Draft: |-
  I once watched a company in which every team met its targets for a year, and the company as a whole delivered less than the year before.

  Nobody was lying. Each team had a measure, each measure was sensible on its own, and each manager did the reasonable thing and maximised it. Design produced more designs. Engineering closed more tickets. Testing tested more per week.

  The trouble is that a company is not a set of teams side by side. It is a chain. Work passes from one to the next, and the whole chain can only move as fast as its slowest link. Everything the faster links produce beyond that pace does not become output. It becomes a pile in front of the slow one.

  So when design had a brilliant quarter, the pile outside engineering grew. People began to work on whatever was nearest. Things were started and parked. More was in progress than ever before, and less was finished.

  The novel about a factory that I keep quoting at you calls this a local optimum: a part of the system made as efficient as possible, at the expense of the system. The engineer behind the best-known car production method put it more bluntly. Making what nobody downstream is ready for is not productivity. It is the most expensive kind of waste, because it looks like work.

  The uncomfortable conclusion is that some people, some of the time, should not be busy. A team upstream of the bottleneck that is fully occupied is hiding a queue.

  What to measure instead? Not how much each team makes. How long a piece of work takes to cross all of them, start to finish.

  Where is your local hero, and what is piling up just downstream?
Notes: |-
  Built from [[💎 Local efficiency can lower the output of the whole]] and [[📖 Goldratt on local optima]], with [[📖 Ohno on waste and pull]] behind it, which I read in bed last week because it was the only thing within reach.

  **Drafted horizontally.** Most of this was written on 14 and 15 October with a temperature, in the notes app, between naps. It shows in the rhythm: short paragraphs, nothing subordinate. I tidied it upright on the 21st and decided the plainness was an improvement.

  The work story is a composite and deliberately vague. It is about utilisation targets in general and no team in particular.

  Noor, first comments sent from Copenhagen: *cut* the paragraph about being ill (*nobody needs your temperature*), *question:* what should a manager measure instead?, *liked* the title. I answered the question in the last third and it is the best part.

  Twelve replies. One person forwarded it to their operations director and was, they report, still employed.
Type: content
Content_Type: 📧 Newsletter
Platform: 📰 Newsletter
Content_Pillar: 🗣️ Opinion
Target_Audience: Managers who are proud of how busy their team is
Repurposed_From: ""
Related_Projects:
  - "[[📂 Slack in the System - 2025 issues]]"
Related_Goals:
  - "[[🎯 Publish 24 issues of Slack in the System]]"
Status: ✅ Published
Publish_Date: 2025-10-23
Views: 1049
Likes: 55
Comments: 12
URL: ""
Action_Items:
  - text: Draft in bed, in the notes app
    completed: true
  - text: Tidy it when upright
    completed: true
  - text: To Noor in Copenhagen
    completed: true
  - text: Remove my temperature
    completed: true
  - text: Schedule 07:30
    completed: true
  - text: "[[📌 Run the reader survey]] alongside this issue"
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
syl-icon: 🦸
created: 2025-10-22
updated: 2025-10-26
demo: true
---

<div class="syl-aurora"></div>

```sylvics-view
EntityDashboardHero
```
