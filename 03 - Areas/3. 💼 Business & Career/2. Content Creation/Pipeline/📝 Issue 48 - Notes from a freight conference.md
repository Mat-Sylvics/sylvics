---
Cover: ""
Hook: I spent yesterday at a freight conference where every second talk promised visibility. **Nobody mentioned that the wild swings they want to see more clearly are mostly made by the supply chain itself.**
Draft: |-
  I am writing this from a hotel in Hamburg, the morning after a day at a freight technology conference. I sat on a panel. I listened to perhaps nine talks. Seven of them contained the word visibility.

  The pitch is always the same. Demand is volatile, supply is volatile, and if only everyone could see further and faster, they could react in time.

  I kept thinking about a paper from the 1990s that a reader of this letter sent me last month. It asks a simple question. Sales of a product in the shops are fairly steady. Why, then, do the orders placed on the factory swing so violently?

  The answer is that the swings are manufactured on the way up the chain. The authors give four causes, and none of them requires anyone to be foolish.

  Each stage forecasts from the orders it receives, not from real sales, and adds a little safety. Each stage orders in batches, monthly or by the full lorry, which turns a trickle into lumps. When supply is short, customers over-order, knowing they will be rationed, and cancel later. And promotions pull demand forward, leaving a hole behind.

  So a small ripple at the till becomes a wave at the warehouse and a storm at the factory. Think of a pharmacy that sells two more boxes than usual, orders an extra case, and causes its wholesaler to order a pallet.

  Here is my quarrel with yesterday. Seeing the storm more clearly from the factory does not help much. What helps is sharing the real sales figure with every stage, ordering smaller and more often, and not rewarding people for buying ahead.

  That is a change to the structure. It is much harder to sell than a dashboard.

  Where in your own system does a small signal get a safety margin added at every handover?
Notes: |-
  **Written and sent from a hotel desk in Hamburg**, on a borrowed sense of occasion and a laptop three days old.

  Built from [[💎 Demand swings grow as they travel away from the customer]] and [[📖 Lee, Padmanabhan and Whang on the bullwhip effect]].

  **How it came together**
  - September: [[Yusuf Demir]] sent me the bullwhip papers, and then we spoke for the first time after a year of letters. Half of this issue is that call.
  - Wednesday 8 October: [[🎫 Freight Tech Forum panel]]. I said one thing badly and two things well. The notes from the corridor afterwards became the opening.
  - Wednesday night: wrote 700 words at the desk, cut 150 on Thursday at 06:40, sent at 07:30, caught the train.

  No customers, no employer, no names from the conference except the conference. Checked twice, tired.

  **Noor** read it on her phone four days before moving country and still sent three: cut the list of talks, *who starts the swing?*, liked the pharmacy.

  > [!note] Updated 20 October
  > Came home with a cold from the train and did not reply to anyone for eleven days. Thirteen replies, all answered late, with an apology that I meant.

  **Built from**

  - [[💎 Demand swings grow as they travel away from the customer]]
  - [[📖 Lee, Padmanabhan and Whang on the bullwhip effect]]
  - [[📖 Forrester on amplification in supply chains]]
  - [[🧩 Bullwhip effect]]

  **Where it was written**

  - [[✈️ Hamburg for the Freight Tech Forum]]
  - [[🛏️ Hamburg conference hotel]]
  - [[📞 Call with Yusuf about the bullwhip papers]]
  - [[📝 Panel notes - Exceptions as a product surface]]
Type: content
Content_Type: 📧 Newsletter
Platform: 📰 Newsletter
Content_Pillar: 💡 Industry Insight
Target_Audience: People in logistics software, and anyone who has watched a small change become a large panic three steps away
Repurposed_From: ""
Related_Projects:
  - "[[📂 Slack in the System - 2025 issues]]"
Related_Goals:
  - "[[🎯 Publish 24 issues of Slack in the System]]"
Status: ✅ Published
Publish_Date: 2025-10-09
Views: 1010
Likes: 58
Comments: 13
URL: ""
Action_Items:
  - text: Notes from the call with Yusuf
    completed: true
  - text: Write the opening from the corridor notes
    completed: true
  - text: Draft at the hotel desk
    completed: true
  - text: To Noor
    completed: true
  - text: Cut 150 words before breakfast
    completed: true
  - text: Send at 07:30 and get to the station
    completed: true
  - text: Reply to readers within two days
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
syl-icon: 🏨
created: 2025-10-08
updated: 2025-10-20
demo: true
---

<div class="syl-aurora"></div>

```sylvics-view
EntityDashboardHero
```
