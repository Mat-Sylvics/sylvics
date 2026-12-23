---
Cover: ""
Hook: There was no issue two weeks ago. I did not forget and I was not on holiday. **I had nothing honest to say, so I said nothing, and I would like to tell you how that went.**
Draft: |-
  There was no issue on 17 July. Some of you noticed. Most of you, I think, did not, and I want to come back to that.

  I did not forget, and I was not away. On the Wednesday night I sat down to finish a draft and found that I did not believe any sentence in it. It was competent. It was about nothing. I could have sent it and you would have skimmed it and neither of us would have been harmed.

  Instead I decided not to. I want to be exact about the feelings, because I had expected only one. First there was relief. Then, by Thursday lunchtime, shame, of the particular kind that belongs to a broken streak. Then, by the weekend, relief again, and that one stayed.

  Two things I had read this year turned out to be useful, which does not often happen on schedule.

  One is a study of how habits form, which found that missing a single day made no measurable difference to whether the habit eventually stuck. A miss is noise. It is the story you tell about the miss that does the damage.

  The other is a book about time whose whole argument is that there will always be more to do than you can do, and that this is not a problem you solve by getting faster. The fortnight I skipped did not create a gap that must now be filled. There is no ledger.

  So here is my rule, revised. One missed issue is an event. Two in a row would be a decision, and I would want to make it on purpose.

  I am glad to be writing to you again.

  What have you kept doing mainly because you were afraid of what stopping once would mean?
Notes: |-
  Short and honest. Sent on the same morning as a conversation at work that I had been putting off for a month, and I think each made the other possible.

  Built from:
  - [[💎 One missed day does not break a habit]], which rests on [[📖 Lally on how long a habit takes]]
  - [[💎 There will always be more to do than a life can hold]], from [[📖 Burkeman on finitude]]

  The decision itself is logged as [[📜 Skip the 17 July issue]]: taken the night before, on purpose, a decision instead of a drift. This issue is where readers were told.

  **What is not in it:** the word *flat*, the heat, the new manager, or [[🕯️ The flat weeks]]. Readers got the newsletter-sized version. The whole version is in the vault.

  Noor's three:
  - *Cut:* the sentence promising it will not happen again. *You do not know that.*
  - *Question:* did anyone notice?
  - *Liked:* relief, then shame, then relief.

  Twenty-eight replies. The answer to her question is that four people noticed and wrote to check on me, and several hundred did not notice at all, which is the more useful fact.

  **Built from**

  - [[💎 One missed day does not break a habit]]
  - [[💎 There will always be more to do than a life can hold]]
  - [[📜 Skip the 17 July issue]]

  **Did anyone notice**

  - **Four** had noticed and written during the gap, three of them people I have never met.
  - **Eleven** described their own streak: a run of days, a blog, a diary kept since 2011. Two said they had been waiting for permission.
  - **One**, from a reader who manages a support team: *we have a streak of days without an incident on the wall and I now think it is why nobody reports the small ones.* That is an issue in itself.
  - Unsubscribes after the skipped fortnight: about the same as any other fortnight. I checked once and closed the tab.
Type: content
Content_Type: 📧 Newsletter
Platform: 📰 Newsletter
Content_Pillar: 🚀 Personal Brand
Target_Audience: Anyone who has broken a streak and is deciding what that means
Repurposed_From: ""
Related_Projects:
  - "[[📂 Slack in the System - 2025 issues]]"
Related_Goals:
  - "[[🎯 Publish 24 issues of Slack in the System]]"
Status: ✅ Published
Publish_Date: 2025-07-31
Views: 975
Likes: 96
Comments: 28
URL: ""
Action_Items:
  - text: Decide on purpose not to send on the 17th
    completed: true
  - text: Tell readers plainly
    completed: true
  - text: Draft in two mornings
    completed: true
  - text: To Noor
    completed: true
  - text: Remove the promise
    completed: true
  - text: Schedule 07:30
    completed: true
  - text: Write back to the four who checked on me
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
syl-icon: 🕳️
created: 2025-07-31
updated: 2025-08-03
demo: true
---

<div class="syl-aurora"></div>

```sylvics-view
EntityDashboardHero
```
