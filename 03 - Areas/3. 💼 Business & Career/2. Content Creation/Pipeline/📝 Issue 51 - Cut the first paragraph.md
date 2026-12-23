---
Cover: ""
Hook: Take the last thing you wrote. Delete the first paragraph. **It reads better, and that should worry you, because the first paragraph is where you were still working out what you thought.**
Draft: |-
  Take the last document you wrote. Delete the first paragraph. Read what is left.

  Nine times in ten it is better, and nothing is missing.

  I learned the trick from a very short video and the reason from a much older book about writing non-fiction, whose author spent a career telling people to strip every sentence down to its working parts. His claim, as I understand it, is that clutter is not really a style problem. Muddled sentences come from a writer who has not yet decided what they mean. The clutter is the sound of someone thinking on the page and leaving the thinking in.

  That explains the first paragraph. It is where you warm up. You explain why the topic matters, how you came to it, what you are about to say. By the second paragraph you have found your point. The reader never needed to watch you look for it.

  It is worse in documents at work, because there the throat-clearing looks like diligence. Background. Context. Purpose of this document. A page goes by before the proposal appears, and the busiest reader, the one whose decision you need, has stopped at the bottom of page one.

  So I have a new habit, and it has two steps. When the draft is done, I delete the opening paragraph and see whether anything breaks. Then I ask what the first sentence would be if I were only allowed one. Usually that sentence exists already, somewhere around the middle. It goes to the top.

  Is short always better? No. Clear is better, and clear is usually shorter, but a document can be brief and still not know what it thinks.

  Which sentence in your last document was the real first sentence?
Notes: |-
  Built from [[💎 Clutter is a failure of thinking before it is a failure of style]] and [[📖 Zinsser on clutter]].

  The title is taken, with thanks to nobody in particular, from [[📱 Writing craft|Cut the first paragraph]], a thirty-second video I saved on the 10th. The video says what to do. The book says why it works. The issue is the second thing.

  **Tested on itself.** The draft had an opening paragraph about how I came to read Zinsser. I cut it. Then I cut the new first paragraph, which was about the video. The issue now starts at what was paragraph three.

  Also tested, privately, on a long document I submitted in September. Its first page could have gone. I did not enjoy finding that out.

  - Noor: for once, **no cut**. *You already did my job.* Question: is short always better? Liked the sentence about throat-clearing.
  - Sent on a plain Thursday in a plain week, between a coffee I had been dreading and a workshop. Fifteen replies, four of them a single line long, which I took as a compliment.

  Length after cutting: **760 words**.
Type: content
Content_Type: 📧 Newsletter
Platform: 📰 Newsletter
Content_Pillar: 🎓 Education
Target_Audience: People who write documents at work that other people have to read
Repurposed_From: ""
Related_Projects:
  - "[[📂 Slack in the System - 2025 issues]]"
Related_Goals:
  - "[[🎯 Publish 24 issues of Slack in the System]]"
Status: ✅ Published
Publish_Date: 2025-11-20
Views: 1145
Likes: 68
Comments: 15
URL: ""
Action_Items:
  - text: Draft
    completed: true
  - text: Cut the first paragraph
    completed: true
  - text: Cut the new first paragraph
    completed: true
  - text: To Noor
    completed: true
  - text: Schedule 07:30
    completed: true
  - text: Try it on one of my own work documents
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
syl-icon: ✂️
created: 2025-11-20
updated: 2025-11-23
demo: true
---

<div class="syl-aurora"></div>

```sylvics-view
EntityDashboardHero
```
