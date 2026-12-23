---
Cover: ""
Hook: A feature is used by 40 percent of the customers who churned. Alarming. **What percentage of the customers who stayed use it?** Until you know, you have a story and not a number.
Draft: |-
  Here is a sentence I heard in a meeting: forty percent of the customers who left us last year were using the old reporting screen.

  The room drew the obvious conclusion. The old reporting screen drives people away. Somebody proposed removing it.

  Nobody asked the other question. Of the customers who stayed, how many use the old reporting screen? If the answer is also forty percent, the screen has nothing to do with anything. If the answer is sixty, the screen is keeping people.

  That second figure has a name. It is the base rate: how common the thing is before you start looking at the interesting group. And there is a well-known piece of research from the 1970s showing that people, including experts, drop the base rate almost the moment they are handed a vivid detail. The detail feels like evidence. The base rate feels like background.

  My statistics lecturer has an example with a detector on a factory line. One packet in a thousand is contaminated. The detector catches ninety-nine percent of those and wrongly flags two percent of clean ones. It beeps. How worried should you be?

  Most people say very. Count it out instead, with a hundred thousand packets. A hundred are contaminated and ninety-nine get flagged. Of the rest, about two thousand get flagged too. So a beep means contamination less than one time in twenty.

  Every alert in every product you own works like this. So does every alarming statistic on a slide.

  The question to ask, each time, in these exact words: how often is that true anyway?
Notes: |-
  Built from [[💎 A number without its base rate is a story]], which comes from [[📖 Tversky and Kahneman on heuristics]] and from one Tuesday evening in February that I barely remember attending.

  **First sponsored issue.** [[🤝 Lumen Roadmaps - newsletter sponsorship]]: forty words, written by me, labelled, above the essay and never inside it. The rules are in [[Sponsorship copy rules]]. I rewrote their suggested line four times and the version that ran did not embarrass me.

  - The metal detector example is Hale's, moved from biscuits to alerts.
  - [[📱 Statistics in a minute|Base rates in sixty seconds]] is where the 100,000 trick comes from: count in whole things.
  - Noor's question was whether a sponsor changes what I can say. Not this one, and the policy says not ever.

  Sent the morning before a late night finishing workshop materials. Eleven replies. Nobody mentioned the sponsor, which is the review I wanted.

  **Sponsor:** Lumen Roadmaps, slot 1 of 4.
Type: content
Content_Type: 📧 Newsletter
Platform: 📰 Newsletter
Content_Pillar: 🎓 Education
Target_Audience: Product people who are shown a striking number at least once a day
Repurposed_From: ""
Related_Projects:
  - "[[📂 Slack in the System - 2025 issues]]"
Related_Goals:
  - "[[🎯 Publish 24 issues of Slack in the System]]"
Status: ✅ Published
Publish_Date: 2025-04-10
Views: 644
Likes: 39
Comments: 11
URL: ""
Action_Items:
  - text: Agree the sponsor line with Lumen
    completed: true
  - text: "Check the copy against [[Sponsorship copy rules]]"
    completed: true
  - text: Draft
    completed: true
  - text: To Noor
    completed: true
  - text: Label the sponsored block
    completed: true
  - text: Schedule 07:30
    completed: true
  - text: Invoice after sending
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
syl-icon: 🎯
created: 2025-04-10
updated: 2025-04-13
demo: true
---

<div class="syl-aurora"></div>

```sylvics-view
EntityDashboardHero
```
