---
Cover: ""
Hook: "Someone writes *customers need bulk export* on a card under *Opportunities*. That is not an opportunity. That is a feature wearing a hat. **Here is the test: could three different solutions answer it?**"
Draft: |-
  There is a column on many product boards headed Opportunities. Go and read what is in it. In my experience, eight cards in ten say something like: bulk export, single sign-on, dark mode, a mobile app.

  Those are not opportunities. Those are features that have been moved one column to the left.

  The distinction comes from a way of working I have been reading about this month, which arranges discovery as a tree. At the top, the outcome you want. Beneath it, the customer problems, needs and wishes that stand between you and that outcome. Beneath each of those, the possible solutions. And beneath those, the small experiments that would tell you whether a solution is any good.

  The second layer is where the discipline is. An opportunity, in this sense, is something true about the customer's world that would still be true if your product did not exist. I cannot get last month's figures to my accountant without retyping them. That is an opportunity. Bulk export is one of several things you might do about it.

  The test I have started using is blunt. Could three genuinely different solutions answer this card? If yes, it is an opportunity. If the card already contains the answer, it is a feature in disguise, and you have skipped the only step where you could have been surprised.

  It matters because of what happens next. A feature can only be built or not built. A problem can be solved cheaply, or partly, or by removing something, or by changing a default.

  And when a customer asks for the feature by name? Thank them, write it down, and ask what they were trying to do when they wished for it.

  Take the top card in your opportunity column. Can you name three ways to answer it?
Notes: |-
  Back after the planned break. Three weeks without an issue, nine days of it beside a lake, and nobody died.

  Built from [[💎 An opportunity is a customer problem and not a feature in disguise]], which came out of reading [[📖 Torres on opportunity trees]] in the first week of September. The picture is [[🧩 Opportunity solution tree]].

  **Sponsored:** the first slot for [[🤝 Tern Analytics - newsletter sponsorship]]. Same rules as always, [[Sponsorship copy rules]]: forty words, mine, labelled, outside the essay. The larger list is why they came. I notice that and try not to let it mean anything.

  **Why now.** A new discovery project opened at work on the 8th and I caught myself, on day one, writing solutions into the column for problems. The issue is addressed to me.

  Noor's three: cut the diagram description (*link the drawing or leave it out*), asked what happens when the customer *asks* for the feature by name, liked *a feature wearing a hat*.

  Quiet reception. Eleven replies. Fine: it is a working issue, not a travelling one.

  **Built from**

  - [[💎 An opportunity is a customer problem and not a feature in disguise]]
  - [[📖 Torres on opportunity trees]]
  - [[💎 Discovery is cheaper than delivery so do more of it]]

  **Sponsor:** Tern Analytics, slot 1 of 2.
Type: content
Content_Type: 📧 Newsletter
Platform: 📰 Newsletter
Content_Pillar: 🎓 Education
Target_Audience: Product managers whose opportunity backlog is a feature list with a different heading
Repurposed_From: ""
Related_Projects:
  - "[[📂 Slack in the System - 2025 issues]]"
Related_Goals:
  - "[[🎯 Publish 24 issues of Slack in the System]]"
Status: ✅ Published
Publish_Date: 2025-09-11
Views: 933
Likes: 46
Comments: 11
URL: ""
Action_Items:
  - text: Agree copy with Tern
    completed: true
  - text: Draft in the first week back
    completed: true
  - text: To Noor
    completed: true
  - text: Label the sponsored block
    completed: true
  - text: Schedule 07:30
    completed: true
  - text: Invoice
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
syl-icon: 🌱
created: 2025-09-11
updated: 2025-09-14
demo: true
---

<div class="syl-aurora"></div>

```sylvics-view
EntityDashboardHero
```
