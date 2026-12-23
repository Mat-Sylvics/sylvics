---
Cover: ""
Hook: Everyone on the project was working flat out. The work was still waiting. **It was waiting in one place, and it was not the place I had been feeding.**
Draft: |-
  There is a scene in a novel about a factory, of all things, in which a troop of scouts goes on a hike. The line keeps stretching out. The fast boys race ahead, the gaps grow, and the whole troop is late. The leader eventually notices that the troop is only ever as fast as its slowest walker, a boy called Herbie with an enormous rucksack, and that nothing the fast boys do makes any difference to when they all arrive.

  So he puts Herbie at the front and shares out the contents of the rucksack.

  I read that on a train this week, coming home from two days with a customer, and had to put the book down, because I have been running my own project like the fast boys.

  Everyone on my team is busy. Design is busy. Engineering is busy. I have been proud of how busy. But the work is not waiting in design or in engineering. It is waiting in one queue, in front of one small group of people who check that things work before customers see them, and that queue has been getting longer since January while I fed more finished work into the back of it.

  An hour saved anywhere else is an hour of nothing. An hour lost at that one point is an hour lost for the whole project. That is the entire insight, and it is strange how hard it is to act on, because the people at the bottleneck never look idle and so never look like the problem.

  This week's question: where does the work on your team actually wait? Not where people are busiest. Where is the pile?
Notes: |-
  Built from [[💎 A bottleneck sets the pace for everything upstream of it]] and [[📖 Goldratt on bottlenecks]]. I am a hundred pages into the novel and already annoyed at how right it is.

  **Where it was written:** on the train back from [[✈️ Rotterdam customer visit]], Wednesday the 5th, laptop on the fold-down table, Pieter asleep opposite. Finished somewhere after the border. Sent on time while travelling, which I am counting as a small win in a week that will need them.

  What I could not put in: the bottleneck on my own launch is testing, I have known it since January, and I have spent three weeks giving design more to do because design was the conversation I enjoyed.

  - Noor's cut: the paragraph explaining who Goldratt was.
  - Her question: *is it always one place?* Usually one at a time.
  - Skipped the walk that morning and it shows in the last third.
Type: content
Content_Type: 📧 Newsletter
Platform: 📰 Newsletter
Content_Pillar: 💡 Industry Insight
Target_Audience: Anyone managing a team where everybody is busy and nothing ships faster
Repurposed_From: ""
Related_Projects:
  - "[[📂 Slack in the System - 2025 issues]]"
Related_Goals:
  - "[[🎯 Publish 24 issues of Slack in the System]]"
Status: ✅ Published
Publish_Date: 2025-02-06
Views: 607
Likes: 36
Comments: 11
URL: ""
Action_Items:
  - text: "Notes: bottleneck, Goldratt, the launch queue (anonymised)"
    completed: true
  - text: Draft on the outward train
    completed: false
  - text: Draft on the return train
    completed: true
  - text: To Noor from the hotel
    completed: true
  - text: Check that nothing identifies the customer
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
syl-icon: 🚧
created: 2025-02-05
updated: 2025-02-09
demo: true
---

<div class="syl-aurora"></div>

```sylvics-view
EntityDashboardHero
```
