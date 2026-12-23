---
Cover: ""
Hook: Every vendor here will sell you a way to see exceptions sooner. **I want to argue that the exception list is not a to-do list. It is the product talking, and most of us have the sound turned off.**
Draft: |-
  PANEL NOTES. Exceptions as a product surface. Hamburg, 8 October. About six minutes of speaking in total, in three or four turns.

  OPENING PROMISE (first turn, under a minute)
  By the end of this session I would like you to look at your exception queue differently: not as work to clear, but as the most accurate description you have of how your operation really runs.

  MAIN POINT, to be said at least three times in different words
  An exception is information about the process. It is not a nuisance in it.

  STORY ONE. The paper list.
  A dispatcher with our software on her second screen and a handwritten list of five items beside the keyboard. She makes the list at seven every morning from the screen and then works from the paper. The system shows her everything. She needs five things. Point: more visibility was not the answer. She already had too much.

  STORY TWO. The corner with the red tags.
  A planner who stopped measuring how fast the exception corner of his warehouse was cleared and began sorting the tags by cause once a week. Three causes made up most of the pile, all of them decisions taken upstream. Point: clearing is service, sorting is learning. (Told with his permission.)

  STORY THREE. The night the exception system had an exception.
  A launch where the part of the product that sorts exceptions began producing duplicates of its own, late at night, at a volume no test had reached. Point: we found it in hours because that part could be switched off by itself. Design your exception handling so that it can fail without taking the rest down. (No names, no numbers, no customer.)

  IF ASKED ABOUT ARTIFICIAL INTELLIGENCE
  Sorting is a fine use of it. Deciding is not, yet. Say so briefly and move on.

  IF ASKED WHAT TO MEASURE
  Not the length of the queue. The number of distinct causes, and whether that number is falling.

  LAST TURN
  Repeat the main point. One question for the room: when did someone last sort your exceptions by cause? Stop. Do not say thank you.
Notes: |-
  Not a written piece: a talk, so *published* here means *said out loud to a room*.

  The outline and the three stories I prepared for [[🎫 Freight Tech Forum panel]] on 8 October, the session on exception handling. Written on Sunday the 5th at the desk while the old laptop made a noise it had not made before.

  **Built from** [[💎 An exception is information about the process and not a nuisance in it]]. Everything on the page is that one note, said three ways.

  **Preparation.** I watched [[🎬 How to Speak]] on the Saturday and Sunday and took three things from it: promise the room something in the first minute, say the main point more than once on purpose, and do not finish by thanking people. This is practice for [[♦️ Speaking to a room]], where I am, generously, at 40.

  **How it went, against the plan**
  - The first five minutes: **too fast.** I got through the opening promise and story one in the time I had rehearsed for the promise alone.
  - Story two: well. People wrote something down.
  - The one line that landed was not in the outline in that form. *Exceptions are the product talking.* It is the title of issue 36 and I had forgotten I owned it.
  - Did not thank the audience. Felt rude. Did it anyway.

  > [!tip] For next time
  > Three stories is one too many for a panel. You get perhaps six minutes in total. Bring two and a sentence.

  **Around the panel**

  - [[✈️ Hamburg for the Freight Tech Forum]]
  - [[🏢 Freight Tech Forum]]
  - [[📝 Issue 36 - Exceptions are the product talking]]
  - [[📝 Issue 48 - Notes from a freight conference]]
  - [[🧠 The morning after launch night]]
Type: content
Content_Type: 📰 Article
Platform: 🎤 Talk
Linked_Client:
  - "[[🤝 Freight Tech Forum - 2025 panel]]"
Content_Pillar: 💡 Industry Insight
Target_Audience: Operations and product people at a freight technology conference, most of them there to buy or sell visibility software
Repurposed_From: Issue 36, said three ways, plus one story from launch night with the names taken out.
Related_Projects:
  - "[[📂 Slack in the System - 2025 issues]]"
Related_Goals:
  - "[[🎯 Make the case for Group Product Manager]]"
Status: ✅ Published
Publish_Date: 2025-10-08
Views: 0
Likes: 0
Comments: 0
URL: ""
Action_Items:
  - text: "Finish [[🎬 How to Speak]]"
    completed: true
  - text: Outline on one page
    completed: true
  - text: Three stories, each under ninety seconds
    completed: true
  - text: Ask Yusuf whether I may tell the red-tag story on a stage
    completed: true
  - text: Rehearse aloud twice in the hotel
    completed: true
  - text: Slow down in the first five minutes
    completed: false
  - text: Write up what worked on the train home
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
syl-icon: 🎤
created: 2025-10-05
updated: 2025-10-10
demo: true
---

<div class="syl-aurora"></div>

```sylvics-view
EntityDashboardHero
```
