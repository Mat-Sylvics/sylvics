---
Cover: ""
Hook: The chart went up, the room went quiet, and the decision was made. Nobody asked where the axis started. **A chart is an argument, and you are allowed to cross-examine it.**
Draft: |-
  Some years ago I won a meeting with a chart. It showed a number going up after a change I had made, and it was a handsome chart, and the room agreed with it in about four seconds.

  The vertical axis started at eighty. The rise that looked like a cliff was from eighty-four to eighty-seven. I did not do that on purpose. The software chose the axis, and I chose not to look.

  There is a small, cheerful book from the 1950s about how statistics mislead, and its lasting point is that hardly any of it requires lying. A cropped axis, an average chosen from three available averages, a comparison quietly left out. The chart is true. The impression is not.

  What I took from it is a change of posture. A chart is not a window onto the data. It is an argument somebody built, with choices in it, and in any other setting we cross-examine arguments. With charts we mostly nod.

  So here are the five questions I now ask, out loud if I can, before a chart is allowed to decide anything.

  What is the axis, and where does it start? What is missing: which months, which customers, which line? Compared with what? Who made it, and what did they hope it would show? And what would this chart have to look like for us to decide the opposite?

  The last one is the best. If no possible version of the chart would change the decision, then the chart is decoration, and the decision was made somewhere else.

  None of this is an accusation. Most misleading charts are made in a hurry by honest people, and I have been one of them.

  Which chart decided something on your team this month? Did anyone ask it a question?
Notes: |-
  Built from [[💎 A chart is an argument and can be cross-examined]] and [[📖 Huff on charts that lie]]. The five questions live in [[🧭 Five questions to ask a chart]], which I wrote out on the 19th so that the issue could simply point at something that already existed.

  A quiet one. Eight replies, no drama, sent in the week everyone at work was waiting for an announcement and nobody was reading anything.

  **Not in the issue:** the chart in question was mine. I won a meeting in 2023 with a bar chart whose axis started at 80. I have used [[House style for charts]] ever since as a form of penance.

  Noor cut a joke about pie charts (*too easy*), asked whether I was calling my colleagues liars (no: hurried), and liked *compared with what*.
Type: content
Content_Type: 📧 Newsletter
Platform: 📰 Newsletter
Content_Pillar: 🎓 Education
Target_Audience: Anyone who has lost an argument to a slide
Repurposed_From: ""
Related_Projects:
  - "[[📂 Slack in the System - 2025 issues]]"
Related_Goals:
  - "[[🎯 Publish 24 issues of Slack in the System]]"
Status: ✅ Published
Publish_Date: 2025-04-24
Views: 661
Likes: 37
Comments: 8
URL: ""
Action_Items:
  - text: Write the framework note first
    completed: true
  - text: Draft
    completed: true
  - text: Find my own 2023 chart and wince
    completed: true
  - text: To Noor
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
syl-icon: 📉
created: 2025-04-24
updated: 2025-04-27
demo: true
---

<div class="syl-aurora"></div>

```sylvics-view
EntityDashboardHero
```
