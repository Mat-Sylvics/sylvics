---
Cover: ""
Hook: Nobody on a roadmap ever writes down what *enough* would look like. So the feature is improved until someone gets bored, and the backlog never loses a line. **Enough is a number, and somebody has to choose it.**
Draft: |-
  Open any roadmap and look for the word enough. You will find better, faster, improved, phase two. You will not find a line that says: when this reaches such-and-such, we stop working on it.

  The result is familiar. A feature ships. It is then improved, quarter after quarter, not because anyone decided it was worth more investment than the alternatives, but because nobody decided it was finished. Work on it ends when the team gets bored or reorganised.

  An economist in the 1950s gave this problem its vocabulary. Real people, he argued, cannot find the best option, because looking has a cost and the options never run out. What sensible people do instead is decide in advance what would be good enough, and take the first thing that clears the bar. He called it satisficing. It sounds like settling. It is actually the only strategy that ends.

  The important word is in advance. A bar chosen afterwards is just a description of where you gave up.

  So I have started adding one line to anything I put on a roadmap. Not a goal. A stopping rule. This is done when the median time falls under so many minutes. This is done when nine in ten new customers get through without help. Then, and this is the hard part, when the number is reached I take the item off the list, even though it could still be better. Everything could still be better.

  It has had an effect I did not predict. Arguments about priority get shorter, because half of them were really arguments about whether something old was finished.

  Pick the oldest item on your roadmap. What number would let you stop?
Notes: |-
  Built from two notes that I did not realise were the same note until April:

  - [[💎 Good enough is a rational stopping rule]], from [[📖 Simon on satisficing]]
  - [[💎 Enough is a number I have to choose]], from [[📖 Housel on enough]]

  One is about work and one is about money. The issue only uses the work half. The money half is mine and stays here: I wrote [[🧭 Enough]] into my values on 12 April, and the number is in the sabbatical notes, not in a newsletter.

  Sent the same morning I presented a test result at work as a range and nobody asked for a single figure, which made me unreasonably cheerful and may explain the tone.

  **Noor's three:** cut the Simon biography; *what is your own enough?* (answered privately); liked the sentence about boredom.

  Fourteen replies. Two people sent me their team's definition of done. Neither contained a number.

  **Built from**

  - [[💎 Good enough is a rational stopping rule]]
  - [[💎 Enough is a number I have to choose]]
  - [[📖 Simon on satisficing]]
  - [[🧩 Satisficing]]
Type: content
Content_Type: 📧 Newsletter
Platform: 📰 Newsletter
Content_Pillar: 🗣️ Opinion
Target_Audience: Product managers whose roadmap has no word for finished
Repurposed_From: ""
Related_Projects:
  - "[[📂 Slack in the System - 2025 issues]]"
Related_Goals:
  - "[[🎯 Publish 24 issues of Slack in the System]]"
Status: ✅ Published
Publish_Date: 2025-05-08
Views: 657
Likes: 43
Comments: 14
URL: ""
Action_Items:
  - text: Notice that the two notes are one note
    completed: true
  - text: Decide how much of the money half to tell (none)
    completed: true
  - text: Draft
    completed: true
  - text: To Noor
    completed: true
  - text: Schedule 07:30
    completed: true
  - text: Reply to the two definitions of done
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
syl-icon: 🧮
created: 2025-05-08
updated: 2025-05-11
demo: true
---

<div class="syl-aurora"></div>

```sylvics-view
EntityDashboardHero
```
