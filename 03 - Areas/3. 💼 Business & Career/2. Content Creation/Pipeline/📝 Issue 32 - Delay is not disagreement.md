---
Cover: ""
Hook: "You asked for a change three weeks ago and nothing has happened. Before you conclude that they disagree: **how long does it take this system to answer anyone?**"
Draft: |-
  A shower in an old building. You turn the tap toward hot and nothing happens, so you turn it further. Still cold. Further. Then the hot water you asked for thirty seconds ago arrives all at once, and you leap back and turn it to cold, and the whole thing starts again in the other direction.

  Nobody in that shower is stupid. Each turn of the tap was a sensible response to what the water was doing at that moment. The trouble is that what the water is doing now is the answer to a question you asked half a minute ago.

  I think a great deal of what we call disagreement at work is this. You ask another team for something. Nothing changes. You ask again, louder, and add a manager. Still nothing, so you escalate, and then the original request lands, followed a week later by the consequences of your escalation, which nobody wanted, least of all you.

  They did not disagree with you. They were three weeks into a five-week queue. You read silence as a no because you did not know how long a yes takes.

  Two things I am trying. First, when I ask for something I ask how long the answer normally takes, and I write that number down next to the request. Second, when I am the slow one, I say so on the day I receive it: this will take a month, and here is why.

  Some of it really is disagreement. But I would rather find that out after one delay than assume it during.

  How long does your system take to answer? Do the people asking know?
Notes: |-
  Built from [[💎 Delays make a sensible reaction look like the wrong one]], straight out of [[📖 Meadows on stocks, flows and delays]]. The concept underneath is [[🧩 Delays in feedback]].

  Written on the first protected Monday morning, 20 January, in one sitting, which has not happened since October.

  **The story from work, names removed:** a request to another team that I took for a refusal and that was simply three weeks into a five-week queue. I chased it twice. The second chase arrived the day before the thing itself.

  Noor: *cut* the second example, *one shower is enough*. Asked whether I was sure it was not also disagreement. Fair. Added the last paragraph.

  Nine replies. The best one: a reader whose team now writes the expected wait next to every request, like a bakery.
Type: content
Content_Type: 📧 Newsletter
Platform: 📰 Newsletter
Content_Pillar: 🎓 Education
Target_Audience: Product managers who have ever said the team is not listening
Repurposed_From: ""
Related_Projects:
  - "[[📂 Slack in the System - 2025 issues]]"
Related_Goals:
  - "[[🎯 Publish 24 issues of Slack in the System]]"
Status: ✅ Published
Publish_Date: 2025-01-23
Views: 598
Likes: 33
Comments: 9
URL: ""
Action_Items:
  - text: "Three notes chosen: delays, feedback, one work story"
    completed: true
  - text: First draft in the Monday morning block
    completed: true
  - text: To Noor
    completed: true
  - text: Cut the second example
    completed: true
  - text: Schedule for 07:30
    completed: true
  - text: Reply to replies
    completed: true
tags:
  - content
  - creator
Header_Schema:
  - color: "#0aaef5"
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
    formula: ""
  - color: "#e5e7eb"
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
    formula: ""
  - color: "#e5e7eb"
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
    formula: ""
  - color: "#e5e7eb"
    icon: 📅
    label: Date
    key: ""
    type: formula
    options: []
    formula: "const s = String(p.Publish_Date && p.Publish_Date.toISODate ? p.Publish_Date.toISODate() : (p.Publish_Date || '')).slice(0, 10); const m = window.moment; return /^\\d{4}-\\d{2}-\\d{2}$/.test(s) && m ? m(s, 'YYYY-MM-DD').format('D MMMM YYYY') : '--';"
    subFormula: "const s = String(p.Publish_Date && p.Publish_Date.toISODate ? p.Publish_Date.toISODate() : (p.Publish_Date || '')).slice(0, 10); const m = window.moment; if (!/^\\d{4}-\\d{2}-\\d{2}$/.test(s) || !m) return ''; const st = String(p.Status || ''); const pl = String(p.Platform || ''); const w = /publish/i.test(st) ? (/newsletter/i.test(pl) ? 'Sent' : /talk/i.test(pl) ? 'Given' : 'Published') : /schedul/i.test(st) ? 'Scheduled' : 'Planned'; return w + ' · ' + m(s, 'YYYY-MM-DD').format('dddd');"
  - color: "#e5e7eb"
    icon: 🤝
    label: For
    key: ""
    type: formula
    options: []
    formula: "const L = [].concat(p.Linked_Client || []).map((x) => String(x && x.path ? x.path : x || '').replace(/^!?\\[\\[|\\]\\]$/g, '').split('|')[0]).filter(Boolean); const F = L.map((n) => app.metadataCache.getFirstLinkpathDest(n, '')).filter(Boolean); if (!F.length) return '--'; return { html: F.map((f) => f.basename.replace(/^[^\\p{L}\\p{N}]+/u, '').split(' - ')[0]).join(', '), link: F[0].path };"
    hideEmpty: true
Dashboard_Layout:
  - color: "#0aaef5"
    icon: 🪝
    label: HOOK
    key: Hook
    type: textarea
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    autoHeight: true
    plainFrame: true
  - color: "#0aaef5"
    icon: 📝
    label: NOTES
    key: Notes
    type: textarea
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    autoHeight: true
    plainFrame: true
  - color: "#0aaef5"
    icon: ☑️
    label: STEPS
    key: Action_Items
    type: action_items
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
    foldDone: true
    itemName: STEP
    itemNames: steps
    flush: true
  - color: "#0aaef5"
    icon: 📊
    label: HOW IT LANDED
    key: ""
    type: content_metrics
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#0aaef5"
    icon: ✍️
    label: DRAFT
    key: Draft
    type: content_draft
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#0aaef5"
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
  - color: "#0aaef5"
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
  - color: "#0aaef5"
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
syl-icon: ⏳
created: 2025-01-23
updated: 2025-01-26
demo: true
---

<div class="syl-aurora"></div>

```sylvics-view
EntityDashboardHero
```
