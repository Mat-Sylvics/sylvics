---
Cover: ""
Hook: When a team is redrawn, everyone asks who is in and who is out. **The better question is what the old structure was producing, and whether the new one will produce anything different.**
Draft: |-
  Sooner or later every company redraws itself. A slide appears with new boxes on it, and for the next month the only conversation is about names: who moved, who reports to whom, whose box got smaller.

  I understand why. It is the part that happens to you. But I have been reading about systems all year, and the central idea of that reading is uncomfortable here. Most of what an organisation produces, good and bad, comes from how it is wired and not from who is sitting in it. Put different people in the same structure and, after a settling period, you get roughly the same results.

  If that is even half true, the names are the least informative thing on the slide.

  So here are the questions I would ask of a new chart, having now been on both sides of one.

  What was the old structure producing that nobody wanted? Be specific. Slow decisions between two particular teams, work that fell between two backlogs, a handover where things were routinely lost.

  Does the new structure remove the cause, or does it only move the people who were standing next to it?

  Where are the new handovers? Every line you erase on a chart, you draw somewhere else. The work that used to cross one boundary now crosses another, and nobody has practice at the new one.

  And how long until anyone could tell whether it worked? Reorganisations are judged within weeks, by mood. Their effects arrive over quarters. That is a delay long enough to hide almost anything.

  I do not think reorganisations are foolish. I think they are large bets, announced as facts.

  If your chart moved this year: what was the old one producing, and has that changed?
Notes: |-
  Built from [[💎 The structure of a system explains more than the people in it]], upstream [[📖 Meadows on why systems surprise us]].

  **The careful one.** It was prompted by [[🎫 All-hands - the reorganisation]] on 29 April and by the five weeks since. None of that is in the issue. I wrote it as a general piece about reorganisations, set it in *a company I once worked with*, and then read it twice from top to bottom asking a single question of each sentence: could a colleague, a customer or a competitor learn anything about my employer from this? Three sentences went. One of them was the best in the draft.

  What I kept for myself:
  - I am angry on behalf of one person and that is not an argument about structure.
  - The new chart may well be right. I do not know yet. That is in the issue, at least.

  Noor *cut* a paragraph that she said was written for one reader, and she was right about who. Fifteen replies, several from people in the middle of the same thing, none from anyone I work with.
Type: content
Content_Type: 📧 Newsletter
Platform: 📰 Newsletter
Content_Pillar: 🗣️ Opinion
Target_Audience: Anyone who has just been moved to a new box on a chart
Repurposed_From: ""
Related_Projects:
  - "[[📂 Slack in the System - 2025 issues]]"
Related_Goals:
  - "[[🎯 Publish 24 issues of Slack in the System]]"
Status: ✅ Published
Publish_Date: 2025-06-05
Views: 703
Likes: 51
Comments: 15
URL: ""
Action_Items:
  - text: Draft as a general piece
    completed: true
  - text: Read once for anything about my employer
    completed: true
  - text: Read a second time for the same thing
    completed: true
  - text: Remove three sentences, including the good one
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
syl-icon: 🪑
created: 2025-06-05
updated: 2025-06-08
demo: true
---

<div class="syl-aurora"></div>

```sylvics-view
EntityDashboardHero
```
