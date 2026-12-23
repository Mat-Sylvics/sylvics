---
sylvics-up: "[[1. Culinary Database]]"
sylvics-fullscreen: true
ContentType: Recipe
Dashboard_Header_Color: "#34d399"
tags:
  - recipe
Meal Type: Dinner
Course: Soup
Rating: 4
Favorite: false
Recipe_Difficulty: Medium
cssclasses:
  - dashboard
Instructions: |-
  Not ramen in any sense the counter at [[🍽️ Noodle Bar Kumo]] would recognise. A weeknight bowl that borrows the shape: broth, noodles, an egg, something green, something from yesterday.

  1. **Eggs first.** Two [[🍅 Eggs]] into boiling water, six and a half minutes, cold tap, peel.
  2. Broth: a litre of chicken stock (Edith's, if a jar has come up the stairs), a thumb of ginger sliced, two cloves of garlic crushed, the white of a spring onion. Simmer **fifteen minutes**, then fish the bits out.
  3. Into the broth: a tablespoon of soy, a teaspoon of miso stirred in off the boil. Taste. It should be slightly too salty on its own.
  4. One leftover roast [[🍅 Chicken thighs|chicken thigh]], shredded, warmed in the broth.
  5. Noodles cooked **separately**, drained, into deep bowls.
  6. A block of [[🍅 Spinach]] into the broth for the last minute.
  7. Broth over the noodles, chicken and spinach on top, egg halved, spring onion greens, a few drops of sesame oil.

  > [!tip] After *Tampopo*
  > I first made this in June. In October, ill on the sofa, I watched [[🍿 Tampopo]], a film in which people take noodle soup more seriously than I take most things, and on the Friday I gave the broth its full fifteen minutes and warmed the bowls. It was the first thing I had cooked in a week, and the best version so far.

  It is the soup in [[⚕️ What I do when I have a cold]], and the reason that note says *soup* and not *toast*.
gallery:
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/2. 🗄️ Reference Library/4. 🌿 Health & Body/Recipes/Weeknight ramen - Photo 1.jpg
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/2. 🗄️ Reference Library/4. 🌿 Health & Body/Recipes/Weeknight ramen - Photo 2.jpg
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
syl-icon: 🍜
Strip_Emojis: true
Ingredients:
  - "[[🍅 Eggs]]: 120g"
  - "[[🍅 Spinach]]: 100g"
  - "[[🍅 Chicken thighs]]: 125g"
  - "[[🍅 Chicken stock]]: 1014g"
  - "[[🍅 Noodles]]: 150g"
Time: "00:35"
Servings: 2
Price: 6.0
Dashboard_Prefix: RECIPE
Dashboard_Prefix_Color: "#86efac"
Centered_Title: true
Immersive_Header: Standard
cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/2. 🗄️ Reference Library/4. 🌿 Health & Body/Recipes/Weeknight ramen Cover.png]]"
Banner: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/2. 🗄️ Reference Library/4. 🌿 Health & Body/Recipes/Weeknight ramen Banner.png]]"
created: 2025-06-13
updated: 2025-10-17
demo: true
---

```sylvics-view
EntityDashboardHero
```
