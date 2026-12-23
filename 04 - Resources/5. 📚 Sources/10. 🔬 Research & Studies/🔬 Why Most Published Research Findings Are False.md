---
Title: Why Most Published Research Findings Are False
Authors: John P. A. Ioannidis
Publisher: PLoS Medicine, volume 2
Date_Published: "2005-08"
Web_Links:
  - title: DOI
    url: https://doi.org/10.1371/journal.pmed.0020124
DOI: 10.1371/journal.pmed.0020124
PDF_Attachment: ""
Related_Areas_Projects:
  - "[[♦️ Statistics for decisions]]"
Linked_Course:
  - "[[00. Statistics for Product Decisions I Hub]]"
Quotes_list: []
Concepts_list:
  - "[[🧩 Base-rate neglect]]"
Annotations:
  - highlight: The formula box
    note: Prior odds, power, bias. Three numbers I have never once put on a results slide.
  - highlight: The corollaries
    note: Small studies, small effects, many relationships tested, flexible analysis. Ticked four as descriptions of our own experiments.
  - highlight: The bias term
    note: One letter standing for every way a result gets nudged between the data and the page. Put a question mark beside its value.
Research_Status: 🗂️ Library
tags:
  - research
  - health
  - statistics
Favorite: false
Rating: ⭐⭐⭐⭐
Quick_Jots: |-
  - Course reading for the hypothesis-testing week of [[00. Statistics for Product Decisions I Hub]]. Read on Saturday 3 May at Lantern Coffee, before slabs with Caleb and seven hours before an anniversary dinner.
  - Six pages and a title built to start a fight. It has been starting one for twenty years.
  - It is not a survey of studies that failed. It is **arithmetic**: given how research is done, what share of the claimed discoveries can be true.
  - The thing I had backwards until this weekend: a [[🔤 p-value]] under 0.05 does not mean a five percent chance the finding is wrong. How often a *significant* result is true depends on how many of the ideas being tested were true to begin with.
  - Which is the base-rate lecture from February again, in a white coat.
Core_Thesis: |-
  Whether a published positive result is true depends on three things besides the data: **how likely the hypothesis was before the study, how much power the study had to detect a real effect, and how much bias crept in** between the measurements and the page. In fields where long shots are tested with small samples and flexible analysis, most results that pass the significance threshold will be false, simply because true effects were rare among the things tried.

  **The limits, as I read them.**

  - **It is a model, not a measurement.** The headline follows from numbers he chooses for prior odds and for bias. Choose kinder ones and *most* becomes *some*. Statisticians who later tried to estimate the false share from the published record in medicine got figures well under a half.
  - **The bias term does much of the work.** One parameter stands for every kind of selective reporting, and its value is a judgement.
  - **It treats a finding as true or false.** Real effects are large, small, or negligible. A true effect too small to matter is counted here as a success.
  - **It is about medicine.** I am carrying it across to product experiments by analogy. The analogy is good, since we also test long shots on small samples and look early, but he did not make it and I should not cite him as if he had.
  - **The title has outrun the paper.** People quote it to dismiss research they dislike. The paper is an argument for better studies and not for believing nothing.

  **Before I call a test a win.** The checklist I made from it, used on the triage test:

  1. How likely was this idea to work before we tested it, honestly.
  2. Was the sample size fixed before we started, or did we stop when it looked good.
  3. How many metrics did we look at, and are we reporting the one that moved.
  4. Report the interval for the difference, not only whether it crossed the line.

  *Still open:* has anyone tried to repeat it on a second customer.
Linked_Skill: "[[♦️ Statistics for decisions]]"
Cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/5. 📚 Sources/10. 🔬 Research & Studies/Why Most Published Research Findings Are False.jpg]]"
Dashboard_Theme: Paper
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Cozy Night Study PC.png
Strip_Emojis: true
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Cover_Alignment: Right
Inherit_Blueprint: ""
sylvics-fullscreen: true
sylvics-up: "[[00. Research & Studies Masterpage]]"
cssclasses:
  - preserve-scroll
  - sylvics-fullscreen
  - sylvics-up
  - sylvics-dashboard
Header_Schema:
- color: '#94a3b8'
  icon: 🚦
  label: Status
  key: Research_Status
  type: select
  options:
  - 📥 Inbox
  - ⏳ Consuming
  - 🗂️ Library
  formula: ''
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: ✍️
  label: Authors
  key: Authors
  type: text
  options: []
  formula: ''
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: 🏢
  label: Publisher
  key: Publisher
  type: text
  options: []
  formula: ''
  folder: ''
  hideZero: false
- color: '#f59e0b'
  icon: ⭐
  label: Rating
  key: Rating
  type: stars
  options: []
  formula: ''
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: 🏷️
  label: Topics
  key: tags
  type: multi_select
  options:
  - research
  - machine-learning
  - ai
  - transformers
  - neuroscience
  - psychology
  - health
  - habits
  - productivity
  - economics
  - biology
  - physics
  - mathematics
  - computer-science
  - career
  - decisions
  - history
  - logistics
  - memory
  - operations
  - product
  - sociology
  - statistics
  - systems
  formula: ''
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: 📅
  label: Published
  key: Date_Published
  type: date
  options: []
  formula: ''
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: 🎓
  label: Skill
  key: Linked_Skill
  type: folder_select
  options: []
  formula: ''
  folder: 02 - Planning/2. ♟️ Strategy/3. ♦️ Skills
  hideZero: true
- color: '#e5e7eb'
  icon: ❤️
  label: Favorite
  key: Favorite
  type: favorite
  options: []
  formula: ''
  folder: ''
  hideZero: false
Dashboard_Layout:
- color: '#94a3b8'
  icon: 📋
  label: Overview
  key: ''
  type: tab_marker
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#94a3b8'
  icon: 🛠️
  label: USED IN
  key: Related_Areas_Projects
  type: vault_links
  folder: ''
  options: []
  options2: []
  width: 50%
  hideZero: false
  allowCreate: true
- color: '#94a3b8'
  icon: 🎓
  label: COURSES
  key: Linked_Course
  type: link_list
  folder: 04 - Resources/5. 📚 Sources/9. 🎓 Courses & Lectures
  options: []
  options2: []
  width: 50%
  hideZero: false
  allowCreate: false
  addLabel: + Link a course
- color: '#94a3b8'
  icon: 🎯
  label: CORE THESIS
  key: Core_Thesis
  type: textarea
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
  autoHeight: true
- color: '#94a3b8'
  icon: ⚡
  label: QUICK JOTS
  key: Quick_Jots
  type: textarea
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
  autoHeight: true
- color: '#94a3b8'
  icon: 🧾
  label: Details
  key: ''
  type: tab_marker
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#94a3b8'
  icon: 🖍️
  label: ANNOTATIONS
  key: Annotations
  type: annotation_clipboard
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#94a3b8'
  icon: 📄
  label: PAPER
  key: PDF_Attachment
  type: pdf_viewer
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: false
- color: '#94a3b8'
  icon: 🔗
  label: Links
  key: ''
  type: tab_marker
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#94a3b8'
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
- color: '#94a3b8'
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
- color: '#94a3b8'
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
- color: '#94a3b8'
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
- color: '#94a3b8'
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
- color: '#94a3b8'
  icon: 🌐
  label: WEB LINKS
  key: Web_Links
  type: sylvics_web_links
  folder: ''
  options: []
  options2: []
  width: 50%
  hideZero: false
  allowCreate: true
- color: '#94a3b8'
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
  notInText: true
- color: '#94a3b8'
  icon: ⏹️
  label: END OF TABS
  key: ''
  type: end_tabs
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#94a3b8'
  icon: 💡
  label: TAKEAWAYS
  key: canvas_break_1
  type: canvas_break
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#94a3b8'
  icon: 🧠
  label: ANALYSIS
  key: analysis_notes_sec
  type: canvas_break
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
Pages_Read: 6
Total_Pages: 6
Lit_Notes_list:
  - "[[📖 Ioannidis on false findings]]"
Perm_Notes_list:
  - "[[💎 A significant result is not the same as a true one]]"
  - "[[💎 A number without its base rate is a story]]"
Related_Figures_list:
  - "[[🏛️ Ronald Fisher]]"
syl-icon: 🧪
Dashboard_Prefix: PAPER
created: 2025-05-03
updated: 2025-07-03
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> ## 🎯 Abstract / Summary
> An essay with a short model. He derives the probability that a research claim is true once it has reached statistical significance, as a function of prior odds, power and bias, and then walks through what the model implies for different kinds of study.
>
> ## 🔑 Key Findings
> - The chance that a significant finding is true can be far below what the threshold seems to promise.
> - It falls when studies are **small**, when the effects sought are **small**, and when **many relationships are tested** with little reason to expect any particular one.
> - It falls with **flexibility**: in design, in definitions, in which outcomes are reported and how they are analysed.
> - It falls where there is money or reputation riding on the answer.
> - It falls in fashionable fields with many teams racing, because the first striking result gets published and the quiet failures do not.
>
> ## 🧠 Methodology & Arguments
> A two-by-two table: true and false hypotheses against positive and negative results. Everything follows from filling in the cells. It is the same table Hale drew for a medical test in week three, with *disease* replaced by *the hypothesis is true*.

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> **The sum that persuaded me.** Suppose one idea in ten that we test is really an improvement. Test a hundred. With decent power we catch eight of the ten real ones. At the usual threshold we also get about five false alarms from the ninety duds. So of thirteen wins, five are nothing. That is before anyone peeks early or picks the best metric.
>
> **At work.** The triage test I presented on 8 May was one test, planned in advance, with the stopping point written down. I am fairly confident in it. I am much less confident in the eleven small *wins* in last year's product review, and I helped write that review.
>
> **In the course.** This went straight into revision for the final, on the page headed *things a small p does not mean*.
>
> **In the newsletter.** It became [[📝 Issue 43 - Significant is not the same as true]] in July. Mei Lin Chen, a reader and a biostatistician, corrected one sentence before it went out, and the issue is better for it.
>
> **See also.** The short film version I watched afterwards, [[🎬 Is Most Published Research Wrong]], and the definitions I keep for [[🔤 Statistical power]] and [[🔤 Prior]].
>
> Notes: [[📖 Ioannidis on false findings]].
