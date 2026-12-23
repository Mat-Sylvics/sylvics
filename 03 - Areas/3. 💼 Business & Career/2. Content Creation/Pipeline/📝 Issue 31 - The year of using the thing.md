---
Cover: ""
Hook: "I have built four note systems and finished none. This year's plan is embarrassingly small: **use the fifth one, as it is, for ninety days, and change nothing.**"
Draft: |-
  Between 2019 and last November I built four systems for keeping my notes. I would like to tell you what I learned from the notes. I cannot, because I mostly learned things from the building.

  System one was a single long document per year. System two was folders, forty deep in places, and ended on an August night when I deleted six hundred notes because the structure was wrong. System three had forty plugins and a daily template that took eleven minutes to fill in. System four was my own design. I abandoned it at seventy percent.

  Here is the pattern, and it took me five years to see it: every rebuild began in a week when a piece of writing had got hard. The tool was never the problem. The tool was the most respectable way available to stop doing the hard thing.

  You will know this from work. A team that cannot decide what to build reorganises its board. A roadmap that will not converge gets a new template. Rework on the container is always available and always feels like progress, because it produces visible change with no risk of being wrong about anything that matters.

  So this year I am running an experiment with one rule. I am using a finished system that I did not design. For ninety days I may not change its structure. When I want to, and I already want to, the urge goes on a list. I am calling it the itch list. It has four items and it is the ninth of January.

  The question for you: what is the thing you rebuild when the real work gets difficult?
Notes: |-
  First issue of the year and the one that says the quiet thing out loud.

  **Built from** [[💎 A system I keep rebuilding is a system I am not using]], which I wrote on New Year's Day and have not been able to argue with since. The decision behind it is [[📜 Use this system for ninety days without changing it]], taken on Sunday the 5th.

  - Assembled with [[🧭 Newsletter issue from three notes]], though honestly this one is a single note and a confession.
  - New masthead numbers from [[Newsletter header template]]: issue 31, same margins as issue 1.
  - Counts as 1 of 24 for [[🎯 Publish 24 issues of Slack in the System]].

  **Noor's three** (Wednesday): *cut* the paragraph listing every app I have tried, *nobody needs the inventory*. *Question:* what happens on day ninety-one? *Liked:* the line about the eleven-minute template.

  > [!note] After sending
  > 1,196 subscribers, 52 percent opened, 14 replies by the evening and 19 by Sunday. Eleven of them were people listing their own rebuilds. One had seven.

  **Built from**

  - [[💎 A system I keep rebuilding is a system I am not using]]
  - [[💎 A finished small thing teaches more than an unfinished large one]]
Type: content
Content_Type: 📧 Newsletter
Platform: 📰 Newsletter
Content_Pillar: 🚀 Personal Brand
Target_Audience: Product people who have rebuilt their own system more often than they have used it
Repurposed_From: ""
Related_Projects:
  - "[[📂 Slack in the System - 2025 issues]]"
Related_Goals:
  - "[[🎯 Publish 24 issues of Slack in the System]]"
Status: ✅ Published
Publish_Date: 2025-01-09
Views: 622
Likes: 41
Comments: 19
URL: ""
Action_Items:
  - text: "Pick the notes: one permanent note, one decision"
    completed: true
  - text: Draft at the kitchen table, three mornings
    completed: true
  - text: Draft to Noor by Tuesday night
    completed: true
  - text: Apply the cut, answer the question in a footnote
    completed: true
  - text: "Run [[Newsletter send checklist]]"
    completed: true
  - text: Schedule for Thursday 07:30
    completed: true
  - text: Reply to every reply by Sunday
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
syl-icon: 🧰
created: 2025-01-09
updated: 2025-01-12
demo: true
---

<div class="syl-aurora"></div>

```sylvics-view
EntityDashboardHero
```
