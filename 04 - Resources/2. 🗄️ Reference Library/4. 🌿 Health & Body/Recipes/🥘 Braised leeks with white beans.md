---
sylvics-up: "[[1. Culinary Database]]"
sylvics-fullscreen: true
ContentType: Recipe
Dashboard_Header_Color: "#34d399"
tags:
  - recipe
Meal Type: Dinner
Course: Main Course
Rating: 5
Favorite: true
Recipe_Difficulty: Medium
cssclasses:
  - dashboard
Instructions: |-
  A Sunday dish, on the Sundays Jonas does not cook. Learned from [[Emil Reuter]], who made it at his counter in ten quiet minutes of talking and forty of not touching the pan.

  1. Three fat [[🍅 Leeks]], trimmed, split lengthways, washed properly. Keep the halves whole.
  2. Wide pan, olive oil and a knob of butter, medium heat. Leeks **cut side down**, salted, until properly golden. Eight minutes. Do not move them about.
  3. Turn. A glass of white wine or water, two spoonfuls of the liquid from the bean jar, a bay leaf, three thyme sprigs.
  4. Lid on, heat low. **35 to 40 minutes.** Longer than you think. A knife should meet no resistance at the root end.
  5. [[🍅 White beans]] in around the leeks for the last ten minutes, lid off, so the liquid reduces to a glaze.
  6. Off the heat: zest and juice of half a [[🍅 Lemon]], black pepper, more oil than seems reasonable.

  Eat with bread to wipe the pan.

  **Cook's notes**

  **Longer than you think.** That is the whole note, and I wrote it to myself on 2 February as [[✏️ Jot - leeks need longer]], typo included.

  The first time (19 January) I took them off at twenty minutes because they *looked* done. They squeaked. The short video I saved afterwards, [[📱 Kitchen skills|Braising leeks properly]], says the same thing Emil had already said: colour is not cooked.

  - Emil's correction in the margin of my card: *lid ON. You are braising, not frying.*
  - His second: jarred beans, and keep the liquid.
  - Mine, after [[📕 Salt, Fat, Acid, Heat|Nosrat]] in August: salt the leeks when they go in the pan, not at the end. They taste of themselves all the way through.

  Jonas's verdict in October: *this is the one you should make for people.*

  *Learned from [[Emil Reuter]], whose own version is on the menu at [[🍽️ Salt & Ember]] most winters.*
gallery:
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/2. 🗄️ Reference Library/4. 🌿 Health & Body/Recipes/Braised leeks with white beans - Photo 1.jpg
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/2. 🗄️ Reference Library/4. 🌿 Health & Body/Recipes/Braised leeks with white beans - Photo 2.jpg
Header_Schema:
- color: '#34d399'
  icon: 🍽️
  label: Meal Type
  key: Meal Type
  type: select
  subFormula: 'const c = Array.isArray(p.Course) ? p.Course[0] : p.Course; return c ? String(c) : ''No course'';'
  subTitle: Course
  subFields:
  - key: Course
    label: Which course is it?
    type: select
    options:
    - Appetizer
    - Starter
    - Soup
    - Salad
    - Bread
    - Main Course
    - Side Dish
    - Sauce
    - Dessert
    - Beverage
  options:
  - Breakfast
  - Brunch
  - Lunch
  - Snack
  - Dinner
  - Late Night
  formula: ''
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: ⏱️
  label: Time
  key: Time
  type: duration
  subFormula: 'const d = Array.isArray(p.Recipe_Difficulty) ? p.Recipe_Difficulty[0] : p.Recipe_Difficulty; return d ? String(d) : ''Difficulty not set'';'
  subTitle: Difficulty
  subFields:
  - key: Recipe_Difficulty
    label: How hard is it?
    type: select
    options:
    - Easy
    - Medium
    - Hard
  options: []
  formula: ''
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: 🔢
  label: Servings
  key: Servings
  type: number
  options: []
  formula: ''
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: 💰
  label: Cost
  key: ''
  type: formula
  options: []
  formula: 'const n = parseFloat(p.Price) || 0; const s = parseFloat(p.Servings) || 1; let c = ''''; try { const fs = dv && dv.page(''03 - Areas/4. 💰 Finances/3. Wealth Management/7. Finance Settings.md''); if (fs && fs.Currency) c = String(fs.Currency); } catch (e) {} return n ? c + (n / s).toFixed(2) : ''Not priced'';'
  subFormula: 'const n = parseFloat(p.Price) || 0; const s = parseFloat(p.Servings) || 1; let c = ''''; try { const fs = dv && dv.page(''03 - Areas/4. 💰 Finances/3. Wealth Management/7. Finance Settings.md''); if (fs && fs.Currency) c = String(fs.Currency); } catch (e) {} return n ? ''a serving · '' + c + n.toFixed(2) + '' for '' + s + (s === 1 ? '' serving'' : '' servings'') : ''Add what the whole recipe costs'';'
  subTitle: Cost
  subFields:
  - key: Price
    label: What the whole recipe costs
    type: number
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: ⭐
  label: Rating
  key: ''
  type: formula
  options: []
  formula: 'const r = Math.max(0, Math.min(5, Math.round(parseFloat(p.Rating) || 0))); const f = p.Favorite === true || p.Favorite === ''true''; return { html: ''<span style="color:#fbbf24;letter-spacing:2px">'' + ''★''.repeat(r) + ''</span><span style="color:rgba(255,255,255,0.22);letter-spacing:2px">'' + ''★''.repeat(5 - r) + ''</span>'' + (f ? ''<span style="color:#f43f5e;margin-left:10px">♥</span>'' : '''') };'
  subFormula: 'const f = p.Favorite === true || p.Favorite === ''true''; const r = parseFloat(p.Rating) || 0; return (r ? r + '' of 5'' : ''Not rated'') + '' · '' + (f ? ''a favourite'' : ''not a favourite'');'
  subTitle: Rating
  subFields:
  - key: Rating
    label: Out of 5
    type: number
  - key: Favorite
    label: A favourite
    type: toggle
  folder: ''
  hideZero: false
Dashboard_Layout:
  - color: "#34d399"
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
  - color: "#34d399"
    icon: 📊
    label: MACROS PER SERVING
    key: ""
    type: recipe_macros
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#34d399"
    icon: 🧺
    label: INGREDIENTS
    key: ""
    type: recipe_ingredients
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#34d399"
    icon: 🍳
    label: INSTRUCTIONS
    key: Instructions
    type: textarea
    autoHeight: true
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#34d399"
    icon: 📷
    label: PHOTOS
    key: gallery
    type: gallery
    slimEmpty: true
    emptyText: "Add a photo of the dish"
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#34d399"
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
  - color: "#34d399"
    icon: 📓
    label: IN THE JOURNAL
    key: ""
    type: journal_mentions
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#34d399"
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
  - color: "#34d399"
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
Minimal_Setup: false
Inherit_Blueprint: ""
syl-icon: 🥬
Strip_Emojis: true
Ingredients:
  - "[[🍅 Leeks]]: 540g"
  - "[[🍅 White beans]]: 400g"
  - "[[🍅 Lemon]]: 50g"
  - "[[🍅 Olive oil]]: 39g"
  - "[[🍅 Butter]]: 10g"
Time: "01:05"
Servings: 2
Price: 6.8
Dashboard_Prefix: RECIPE
Dashboard_Prefix_Color: "#86efac"
Centered_Title: true
Immersive_Header: Standard
cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/2. 🗄️ Reference Library/4. 🌿 Health & Body/Recipes/Braised leeks with white beans Cover.png]]"
Banner: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/2. 🗄️ Reference Library/4. 🌿 Health & Body/Recipes/Braised leeks with white beans Banner.png]]"
created: 2025-01-19
updated: 2025-11-16
demo: true
---

```sylvics-view
EntityDashboardHero
```
