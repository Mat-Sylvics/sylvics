---
Cover: ""
Hook: Twenty-three issues, one of them a week late, one of them four hundred words long, and one of them not written at all. **Here they all are, in order, with the sentence each one was really about.**
Draft: |-
  This is the last letter of the year, and it is an index.

  At the start of January there were 1,180 of you. This morning there are 2,451. More than half of you arrived partway through, a good many of you in four days in June, and have never seen the first half. So here is all of it, in order.

  31 The year of using the thing
  32 Delay is not disagreement
  33 Where the work actually waits
  34 The estimate I gave and the one I should have
  35 What a launch teaches that a plan cannot
  36 Exceptions are the product talking
  37 Base rates for product people
  38 The chart that won the meeting
  39 Enough is a roadmap decision
  40 A box that changed the map
  41 When the org chart moves
  42 Your backlog is a stock, not a list
  43 Significant is not the same as true
  44 The fortnight I did not write
  45 Pull, do not push
  46 Opportunities are not features
  47 Who chose your important problem
  48 Notes from a freight conference
  49 Local heroes, global slowdowns
  50 An interval is a kindness
  51 Cut the first paragraph
  52 What I got wrong this year
  53 This one

  That is twenty-three. I said twenty-four in January. Issue 34 went out a week late and I made the week up. In July there was a fortnight in which I had nothing honest to say, and I said nothing, and I did not make that one up. I have decided the count is twenty-three and not twenty-four minus one.

  If you only read three, read 34, 42 and 44. One is about being late, one is about a bathtub, and one is about not writing. They are the three I least wanted to send.

  Reading them back in a row, I can see what the year was about, which I could not see from inside it. It was about queues. Backlogs, bottlenecks, delays, estimates, exceptions: nearly every issue is, underneath, about work waiting somewhere and somebody misreading why.

  Issue 31 was a promise to stop rebuilding my own tools and use them. I kept it. Everything on this list was written in the same system, unchanged since January, and I think the list is the evidence.

  Thank you for reading, and particularly for writing back.

  One question to end the year. If you laid out everything you made in 2025 in a single column, what would it turn out to have been about?
Notes: |-
  **The year index, and the last issue of 2025.**

  Built, for the second time this year, from [[💎 A system I keep rebuilding is a system I am not using]]: issue 31 opened the year with that note and this one closes it. The page of links is [[📌 Build the 2025 index of issues]], started on the 13th and finished the night before sending.

  **The count.** 31 to 53 is twenty-three issues against [[🎯 Publish 24 issues of Slack in the System]]. The February miss was made up. The July one was not, by decision. Twenty-three. Not twenty-four. I am surprised by how little the missing one stings and how much I still noticed it this morning.

  **The list.** 2,451 subscribers at send. It was 1,180 on New Year's Day.

  **Making it** was the best part: three evenings rereading everything in order, which I had never done. Things I did not know until I saw them in a row:
  - Nine of the twenty-three are about a queue.
  - I use the word *honest* too often.
  - The issues I dreaded sending are the ones people answered.

  Noor's three: cut the thank-you paragraph down to two lines, *which one would you unsend?* (none, though 38 could be shorter), liked the one-sentence summaries.

  The whole year, with everything that is not the newsletter, is in [[2025]].

  > [!note]
  > Next: issue 54 on 8 January. There is an idea. It is about a bathtub of a different kind.

  **Built from**

  - [[💎 A system I keep rebuilding is a system I am not using]]
  - [[💎 An issue is three notes that already agree with each other]]
  - [[🕯️ A year of using the thing]]
Type: content
Content_Type: 📧 Newsletter
Platform: 📰 Newsletter
Content_Pillar: 🚀 Personal Brand
Target_Audience: Everyone who subscribed this year, and especially the 1,271 who arrived after January and have no idea what came before
Repurposed_From: ""
Related_Projects:
  - "[[📂 Slack in the System - 2025 issues]]"
Related_Goals:
  - "[[🎯 Publish 24 issues of Slack in the System]]"
  - "[[🎯 Reach 2,500 newsletter subscribers]]"
Status: ✅ Published
Publish_Date: 2025-12-18
Views: 1275
Likes: 118
Comments: 41
URL: ""
Action_Items:
  - text: "[[📌 Build the 2025 index of issues]]"
    completed: true
  - text: Reread all twenty-three in order
    completed: true
  - text: One sentence per issue for the linked page
    completed: true
  - text: Draft the letter around the list
    completed: true
  - text: To Noor
    completed: true
  - text: Check all 23 links by hand
    completed: true
  - text: Schedule 07:30
    completed: true
  - text: Close the dashboard until January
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
syl-icon: 🗂️
created: 2025-12-18
updated: 2025-12-21
demo: true
---

<div class="syl-aurora"></div>

```sylvics-view
EntityDashboardHero
```
