---
ContentType: Media
Type: Article
Article_Status: ✅ Finished
Author: Erik Bernhardsson
URL: https://erikbern.com/2019/04/15/why-software-projects-take-longer-than-you-think-a-statistical-model.html
Rating: ⭐⭐⭐⭐
Favorite: true
cssclasses:
  - preserve-scroll
  - sylvics-fullscreen
  - sylvics-up
  - sylvics-dashboard
Created: 2025-02-21
Tags:
  - technology
  - statistics
  - estimation
Published: "2019"
Cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/5. 📚 Sources/7. 📰 Articles/Why software projects take longer than you think Cover.jpg]]"
Quick_Jots: |-
  - Found on Friday 21 February, nine days after I stood in a room and recommended [[📜 Slip the launch from 18 February to 11 March]]. The essay I needed, a fortnight too late to need it.
  - Finished on Saturday morning at Lantern Coffee and wrote both notes before climbing. It was the first Saturday in three weeks that felt like one.
  - An engineer with a dataset, not a pundit with an opinion. He plots how long tasks really took against how long people said they would.
  - The finding that undid me: **our estimates are quite good at the typical case.** Half the tasks finish around or under the estimate. The damage is all in the other half, where a task can run over by any amount.
  - I had thought I was bad at estimating. I am fine at the median and I was promising the median to Sales as if it were a ceiling.
  - Nothing quoted from it. The line I keep beside it is Bennett's [[💬 The chief beauty about the constant]]: nobody can spend time in advance, and an estimate is a promise about hours that have not been issued yet.
  - The person who would have recognised the chart at once is [[🏛️ W. Edwards Deming]]. It is an essay about variation, and I had been managing an average.
Core_Thesis: "The ratio of actual time to estimated time is not spread evenly around one. It is **skewed, with a long right-hand tail**: a task can come in a little early, and it can come in several times late. So the median overrun is small, the average is much larger, and when you add tasks together the total is dominated by the few that blew up. A project plan made of honest typical-case estimates will therefore be late, and the more uncertain its pieces, the later."
Linked_Skill: "[[♦️ Statistics for decisions]]"
sylvics-fullscreen: true
sylvics-up: "[[📰 0. Articles Masterpage]]"
Dashboard_Theme: Article
Header_Schema:
  - color: "#06b6d4"
    icon: 🚦
    label: Status
    key: Article_Status
    type: select
    options:
      - 📥 Inbox
      - ⏳ In Progress
      - ✅ Finished
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: ✍️
    label: Author
    key: Author
    type: text
    options: []
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 🏷️
    label: Topics
    key: Tags
    type: multi_select
    options:
      - clipping
      - technology
      - science
      - business
      - politics
      - health
      - culture
      - philosophy
      - economics
      - society
      - history
      - self-improvement
      - career
      - estimation
      - note-taking
      - productivity
      - reading
      - statistics
      - stoicism
      - systems
      - writing
    formula: ""
    folder: ""
    hideZero: false
  - color: "#f59e0b"
    icon: ⭐
    label: Rating
    key: Rating
    type: stars
    options: []
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 📅
    label: Published
    key: Published
    type: date
    options: []
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 🌐
    label: Read Online
    key: URL
    type: url
    options: []
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 🎓
    label: Skill
    key: Linked_Skill
    type: folder_select
    options: []
    formula: ""
    folder: 02 - Planning/2. ♟️ Strategy/3. ♦️ Skills
    hideZero: true
  - color: "#e5e7eb"
    icon: ❤️
    label: Favorite
    key: Favorite
    type: favorite
    options: []
    formula: ""
    folder: ""
    hideZero: false
Dashboard_Layout:
  - color: "#06b6d4"
    icon: 📋
    label: Overview
    key: ""
    type: tab_marker
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#06b6d4"
    icon: 🎯
    label: CORE THESIS
    key: Core_Thesis
    type: textarea
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    autoHeight: true
  - color: "#06b6d4"
    icon: ⚡
    label: QUICK JOTS
    key: Quick_Jots
    type: textarea
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    autoHeight: true
  - color: "#06b6d4"
    icon: 🔗
    label: Links
    key: ""
    type: tab_marker
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#06b6d4"
    icon: 💬
    label: QUOTES
    key: Quotes_list
    type: link_list
    folder: 04 - Resources/4. 🧠 Micro-Knowledge/1. 💬 Quotes
    options: []
    options2: []
    width: 50%
    hideZero: true
    allowCreate: true
    addLabel: + Link a quote
  - color: "#06b6d4"
    icon: 🧩
    label: KEY CONCEPTS
    key: Concepts_list
    type: link_list
    folder: 04 - Resources/4. 🧠 Micro-Knowledge/5. 🧩 Concepts
    options: []
    options2: []
    width: 50%
    hideZero: true
    allowCreate: true
    addLabel: + Link a concept
  - color: "#06b6d4"
    icon: 📖
    label: LITERATURE NOTES
    key: Lit_Notes_list
    type: link_list
    folder: 05 - Literature
    options: []
    options2: []
    width: 50%
    hideZero: true
    allowCreate: true
    addLabel: + Link a literature note
  - color: "#06b6d4"
    icon: 💎
    label: PERMANENT NOTES
    key: Perm_Notes_list
    type: link_list
    folder: 06 - Permanent
    options: []
    options2: []
    width: 50%
    hideZero: true
    allowCreate: true
    addLabel: + Link a permanent note
  - color: "#06b6d4"
    icon: 🏛️
    label: RELATED FIGURES
    key: Related_Figures_list
    type: link_list
    folder: 04 - Resources/3. 🌐 Entities/1. 👥 People/🏛️ Figures
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
    addLabel: + Link a figure
  - color: "#06b6d4"
    icon: 🔗
    label: LINKED FROM
    key: ""
    type: linked_from
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
    notInText: true
  - color: "#06b6d4"
    icon: ⏹️
    label: END OF TABS
    key: ""
    type: end_tabs
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#06b6d4"
    icon: 💡
    label: TAKEAWAYS
    key: action_takeaway_sec
    type: canvas_break
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#06b6d4"
    icon: 📰
    label: ARTICLE NOTES
    key: content_sec
    type: canvas_break
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Futuristic SciFi Library.png
Strip_Emojis: true
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Cover_Alignment: Right
Inherit_Blueprint: ""
Quotes_list:
  - "[[💬 The chief beauty about the constant]]"
Concepts_list:
  - "[[🧩 Planning fallacy]]"
  - "[[🧩 The outside view]]"
Lit_Notes_list:
  - "[[📖 Bernhardsson on why projects run late]]"
Perm_Notes_list:
  - "[[💎 Late projects are late by a multiple and not by a margin]]"
  - "[[💎 My launch estimates ignore every launch I have seen]]"
Related_Figures_list:
  - "[[🏛️ W. Edwards Deming]]"
syl-icon: 📈
Dashboard_Prefix: ARTICLE
updated: 2025-03-02
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> - Give two numbers: the typical case and the bad case, and say which one a promise to a customer should be built on.
> - Pad by ratio, never by a flat margin. *Plus a week* is the wrong shape for an error that multiplies.
> - Find the task I understand least and treat its estimate as the plan's real risk. In January that was the load test, and it had the thinnest line in the plan.
> - Check against the record. Eight earlier launches at work, looked up afterwards, ran late more often than not and by weeks. That is [[💎 My launch estimates ignore every launch I have seen]], and Kahneman has a name for the habit: [[🧩 Planning fallacy]].
> - It became [[📝 Issue 34 - The estimate I gave and the one I should have]], sent on 27 February, a week late, which the readers enjoyed more than I did.
> - The two words the essay turns on have their own notes, [[🔤 Median]] and [[📐 Expected value]]. The gap between them is the whole lesson, and the first thing filed under [[♦️ Statistics for decisions]] that was about my own work.

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> **The puzzle he starts from.** Everyone knows projects overrun. But if people were simply optimistic by some fixed amount, we would have learned to correct for it long ago. Something about the shape of the error must make it hard to learn from.
>
> **The model.** Take the blow-up factor, actual divided by estimated. Suppose it follows a distribution where the logarithm is bell-shaped, so that half as long and twice as long are equally likely. Then the median factor is one. People are right in the typical case. But the mean is above one, and how far above depends entirely on how wide the spread is.
>
> **Why the sum is worse than the parts.** Add up a dozen such tasks and the total is not twelve typical cases. One or two will land far out in the tail and they will outweigh the rest. He simulates this, and shows that a single very uncertain task can account for most of the overrun of a whole project.
>
> **The check against data.** He takes a public set of real estimates and outcomes and finds what the model predicts: a median near one, a tail to the right, a mean well above.
>
> **What I added.** This is the lecture on skewed distributions from week two of the course, wearing my own project's clothes. I had handed in an assignment on describing data on the Tuesday of that same week and still did not connect the two until I saw his chart.
>
> Notes: [[📖 Bernhardsson on why projects run late]]. The claim: [[💎 Late projects are late by a multiple and not by a margin]].

```sylvics-view
EntityDashboardHero | {section: 2}
```
