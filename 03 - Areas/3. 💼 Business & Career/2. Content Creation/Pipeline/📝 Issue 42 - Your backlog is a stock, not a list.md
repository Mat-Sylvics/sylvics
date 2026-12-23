---
Cover: ""
Hook: You have spent three hours putting the backlog in order. It is exactly as long as it was. **A backlog is not a list you sort. It is a bathtub, and you have been rearranging the water.**
Draft: |-
  Every other Monday, on teams all over the world, a group of people spends an hour or three putting a backlog in order. They argue about whether this item is more important than that one. They move things up. They move things down. They leave with a strong sense of having done something.

  The backlog is the same length it was when they sat down.

  I want to offer a different picture, and it is a bathtub.

  A bathtub has a tap, a plughole and a level. The level is how much water is in it. Only two things change the level: water coming in through the tap and water going out through the plughole. You can stir the water. You can push it to one end. You can arrange it very carefully in order of importance. The level does not care.

  A backlog is the water. The tap is every request, bug, idea and promise that arrives. The plughole is what your team finishes, plus what you delete. Prioritising is stirring.

  Stirring is not useless. It decides which water leaves first. But if the tap runs faster than the drain, the tub fills, however good your ordering is, and it fills for ever.

  There is even a small piece of arithmetic for it. If forty items arrive each month and your team completes thirty, the backlog grows by ten a month. That is the whole forecast. And the average wait for an item is roughly the size of the backlog divided by how fast things leave: a backlog of three hundred, draining at thirty a month, means the item you add today is ten months from the plughole.

  So there are only three honest moves. Open the drain: finish more, which usually means starting less. Close the tap: say no at the point of entry, not six months later. Or pull the plug on purpose: delete the bottom half and see who notices.

  What comes into your backlog each month, and what leaves? Do you know either number?
Notes: |-
  **The one that travelled.**

  Built from [[💎 A backlog is a stock and only the outflow shrinks it]]. The picture is five months older than the issue: [[🔍 Draw the backlog as a bathtub]], one line in January. The arithmetic is [[📐 Little's law]], added on the Sunday before. The drawing is from [[Bathtub diagram set]].

  **How it was made**
  - 14 June: rewrote the opening after watching [[🎬 The clues to a great story]]. Start with the three hours, not with the definition.
  - 15 June: Little's law, so that the tub has numbers.
  - 17 June: [[Noor Haddad]] returned her three. The *cut* was my favourite sentence. It lives on in [[✏️ Jot - Noor's cut]] and I still think she was wrong and I still took it out.

  **What happened next**
  - Thursday 19 June, 07:30: sent to about 1,400 people. It read the way I wanted. An ordinary morning.
  - Friday 20 June: [[Linnea Åkesson]] recommended it in *Small Batches*, as we had loosely agreed she might on the call a week earlier. **140 new subscribers by the evening.** I was at my mother's table in Averley, refreshing a dashboard, which I am not proud of.
  - Sunday 22 June: **310 in four days. 1,712 readers.**
  - Forty-two replies. Answering them was [[📌 Thank Linnea and reply to the new readers]] and took until the 25th. Forty-two replies is a lot of sincerity.

  > [!warning] Note to self
  > It was not my best issue. It was a clear one with a picture in it, sent to the right person's list. Do not start writing for the dashboard.

  **Built from**

  - [[💎 A backlog is a stock and only the outflow shrinks it]]
  - [[📖 Meadows on stocks, flows and delays]]
  - [[🧩 Stocks and flows]]
  - [[📐 Little's law]]

  **Forty-two replies, sorted**

  Sorted by cause, as issue 36 told me to.

  - **About nineteen:** *we do this every fortnight and I have never thought to count the tap.*
  - **Eight** asked for the drawing. Sent it.
  - **Six** disagreed: prioritising matters because the top is all you will ever do. Correct, and it is in the issue, in one sentence they skipped.
  - **Four** came from Linnea's readers and wanted to tell me about kanban boards in small workshops. These were the best ones.
  - **Three** were from people deleting the bottom half that afternoon. One reported back: nobody noticed.
  - **Two** offered sponsorship. Pointed both at the policy.

  See also [[Subscriber growth chart script]], written this week so that I look at the curve once a month and not once an hour.
Type: content
Content_Type: 📧 Newsletter
Platform: 📰 Newsletter
Content_Pillar: 🎓 Education
Target_Audience: Product managers who prioritise a backlog every fortnight and wonder why it never gets shorter
Repurposed_From: ""
Related_Projects:
  - "[[📂 Slack in the System - 2025 issues]]"
Related_Goals:
  - "[[🎯 Publish 24 issues of Slack in the System]]"
  - "[[🎯 Reach 2,500 newsletter subscribers]]"
Status: ✅ Published
Publish_Date: 2025-06-19
Views: 1640
Likes: 214
Comments: 42
URL: ""
Action_Items:
  - text: Pick up the January idea
    completed: true
  - text: Rewrite the opening as a story
    completed: true
  - text: Add Little's law with round numbers
    completed: true
  - text: Draw the tub
    completed: true
  - text: To Noor
    completed: true
  - text: Take out the sentence. Keep it in the inbox
    completed: true
  - text: Schedule 07:30
    completed: true
  - text: "[[📌 Thank Linnea and reply to the new readers]]"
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
syl-icon: 🛁
created: 2025-06-19
updated: 2025-06-25
demo: true
---

<div class="syl-aurora"></div>

```sylvics-view
EntityDashboardHero
```
