---
cssclasses:
  - sylvics-dashboard
sylvics-up: "[[📱 0. Short Form Masterpage]]"
sylvics-fullscreen: true
Dashboard_Theme: ShortForm
Cover_Alignment: Right
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Cyberpunk Neon Smartphones.png
Cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/5. 📚 Sources/3. 📱 Short Form/Statistics in a minute Cover.jpg]]"
Title: Statistics in a minute
Dashboard_Subtitle: ""
ShortForm_Status: 🗂️ Library
tags:
  - short-form
Favorite: true
Video_Links:
  - title: Base rates in sixty seconds
    link: ""
    saved: 2025-02-18
    takeaway: |-
      The set-up: a town has 85 green taxis and 15 blue. A witness to a night-time accident says the taxi was blue, and tests show the witness gets colours right 80 percent of the time. How likely is it that the taxi was blue?

      Most people say 80 percent. The teacher draws 100 taxis as dots and counts. The witness would call 12 of the 15 blue ones blue, and would also call 17 of the 85 green ones blue. So 29 taxis get called blue and only 12 of them are. About 41 percent.

      The line I saved it for: the witness is not the only evidence. The town is evidence too, and it was there first.

      Generic clip, no creator noted. Saved on the tram home from lecture 4, on the day the launch should have happened, because the dots did in a minute what the textbook's medical test had not done in a chapter. It is the picture I wish [[🎓 Lecture 3 - Probability and base rates]] had opened with. Filed beside [[🔤 Base rate]] and [[📐 Bayes' rule]], under [[00. Statistics for Product Decisions I Hub]].
  - title: A confidence interval is not what you think
    link: ""
    saved: 2025-04-08
    takeaway: |-
      The true value does not move. It is fixed and unknown. What varies from sample to sample is the interval, so the 95 percent has to describe the method that draws intervals, not this one interval.

      The picture: a hundred samples, a hundred horizontal bars, one vertical line for the truth. About ninety-five bars cross the line and about five miss. You are holding one bar and you do not know which kind it is. A wider bar is not a worse result. It is an honest report of a small sample.

      A generic clip from a statistics teacher, about ninety seconds, saved on the tram on the evening the midterm came back at 68. I lost marks on exactly this. For three weeks my notes had said, in my own confident handwriting, that there is a 95 percent chance the true value lies inside the interval I calculated. It sounds right, it is what everybody says in meetings, and it is wrong. [[Hale Winter]] had written 'nearly' in the margin, which from him is severe. The repair, as I now say it: if I repeated the whole study many times and built an interval the same way each time, about 95 in 100 of those intervals would contain the true value, and this is one of them. The old sentence is still in [[🔤 Confidence interval]], crossed out, so that I can see what I used to think.

      Why a clip worked where lecture 6 had not: I was a week behind and half asleep in that lecture, and the hundred bars are a picture. I can hold a picture. Used since in the final in June, where the question came up and I drew the bars in the margin first, and at work whenever a dashboard shows a single number with no range. I ask how wide the bar is. People have started to see me coming. Filed with the rest of [[00. Statistics for Product Decisions I Hub]].
  - title: Regression to the mean with free throws
    link: ""
    saved: 2025-09-16
    takeaway: |-
      A class takes ten free throws each. The teacher picks out the five best scorers and the five worst and has them all shoot again. The best five do worse the second time. The worst five do better. Nobody was coached in between.

      Why: a score is skill plus luck. An extreme score usually had extreme luck in it, and luck does not repeat. The second attempt lands nearer each person's own average.

      The sting: if you had praised the best group and told off the worst, you would conclude that praise harms and criticism works. You would be wrong, and you would have data.

      Shown by [[Hale Winter]] in the first lecture of the autumn module, [[🎓 Lecture 11 - Regression to the mean]], with the room asked to predict the second round first. I predicted wrongly, in pen. A generic clip, no name kept. He follows it with a biscuit factory, naturally. The idea itself is written up in [[🧩 Regression to the mean]], and the clip is filed under [[00. Statistics for Product Decisions II Hub]].
Header_Schema:
  - color: "#ec4899"
    icon: 🚦
    label: Status
    key: ShortForm_Status
    type: select
    options:
      - 📥 Inbox
      - ⏳ Consuming
      - 🗂️ Library
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 🎞️
    label: Clips
    key: Clips_Count
    type: formula
    options: []
    folder: ""
    hideZero: false
    formula: "const raw = p.Video_Links; const v = (Array.isArray(raw) ? raw : raw && Array.isArray(raw.values) ? raw.values : []).filter(x => x && typeof x === 'object'); return v.length === 1 ? '1 clip' : v.length + ' clips';"
  - color: "#e5e7eb"
    icon: 🗓️
    label: Last Saved
    key: Clips_Last_Saved
    type: formula
    options: []
    folder: ""
    hideZero: false
    formula: "const raw = p.Video_Links; const v = (Array.isArray(raw) ? raw : raw && Array.isArray(raw.values) ? raw.values : []).filter(x => x && typeof x === 'object'); const d = v.map(x => String(x.saved || '').slice(0, 10)).filter(s => /^\\d{4}-\\d\\d-\\d\\d$/.test(s)).sort().pop(); return d ? window.moment(d).format('D MMM YYYY') : '--';"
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
  - color: "#ec4899"
    icon: 🎞️
    label: CLIPS
    key: Video_Links
    type: video_links
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#ec4899"
    icon: 🔗
    label: LINKED FROM
    key: ""
    type: linked_from
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    notInText: true
syl-icon: 📊
Dashboard_Prefix: SHORT FORM
Minimal_Setup: false
Immersive_Header: Standard
created: 2025-02-18
updated: 2025-09-21
demo: true
---

```sylvics-view
EntityDashboardHero
```
