---
Cover: ""
Hook: A mathematician used to sit down at lunch with colleagues and ask what the important problems in their field were. Then he asked why they were not working on them. **He was not invited back. I think he was right.**
Draft: |-
  There was a mathematician at a famous research laboratory in the last century who had a habit that made him unpopular at lunch. He would sit down with scientists from another department and ask them what the important problems in their field were. They would tell him. A week or so later he would ask what important problems they themselves were working on. And after a while he asked the third question: if what you are doing is not important, why are you working on it?

  By his own account he was not welcome at that table afterwards. He also noted, years later, which of those colleagues had gone on to do the work that people remembered.

  I have been turning this over for a month, because I think it applies with some force to my trade.

  A product manager is handed problems. There is a roadmap, there are commitments, there is a queue of stakeholders. It is entirely possible to be diligent, well regarded and busy for a decade without once having chosen what to work on. The work arrives pre-selected, and doing it well feels like the job.

  His point was that importance is not a property that gets assigned to you. Somebody chose those problems, on some basis, at some earlier time. If you have never asked what the basis was, you do not know whether you are working on the most valuable thing within reach or merely the most recently requested.

  I do not think the answer is to ignore the roadmap. I think it is to hold, privately and in writing, your own short list of what matters most in your area, and to notice how far it is from what you did this week.

  What are the important problems in your product? Why are you not working on them?
Notes: |-
  Built from [[💎 Important problems are chosen and not assigned]] and [[📖 Hamming on important problems]].

  I have had the lecture on a list since spring and kept not watching it. Wrote the issue from the transcript, read on the tram in the first half of September. I finally watched the recording the day after this went out, on a Friday when I had just sent something else that mattered and needed an hour of somebody being stern.

  **What is underneath.** I have spent August and September writing down what I have done in five years, for reasons that are not the newsletter's business. Doing that makes it very clear which of the work I chose and which I was given. The proportion is not flattering. That is the engine of this issue and it appears nowhere in it.

  - Noor (from a flat full of boxes): cut the second anecdote, *who gets to choose, though?*, liked *he was not invited back*.
  - Eighteen replies, more than usual, several long. This one landed on people at a particular point in a career.

  **Read alongside**

  - [[🎬 You and Your Research]]
  - [[💎 Knowing how I work is part of the job]]
  - [[📰 Managing Oneself]]
Type: content
Content_Type: 📧 Newsletter
Platform: 📰 Newsletter
Content_Pillar: 🗣️ Opinion
Target_Audience: Mid-career product people who are good at the roadmap they were handed
Repurposed_From: ""
Related_Projects:
  - "[[📂 Slack in the System - 2025 issues]]"
Related_Goals:
  - "[[🎯 Publish 24 issues of Slack in the System]]"
Status: ✅ Published
Publish_Date: 2025-09-25
Views: 980
Likes: 63
Comments: 18
URL: ""
Action_Items:
  - text: Read the transcript, write from the literature note
    completed: true
  - text: Draft
    completed: true
  - text: To Noor
    completed: true
  - text: Schedule 07:30
    completed: true
  - text: Watch the actual lecture
    completed: true
  - text: Answer the long replies properly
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
syl-icon: 🔭
created: 2025-09-25
updated: 2025-09-28
demo: true
---

<div class="syl-aurora"></div>

```sylvics-view
EntityDashboardHero
```
