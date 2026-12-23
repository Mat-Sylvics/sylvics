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
  Mum's Christmas Eve dish, written down for the first time on 24 December 2025, standing next to her at the stove in [[🏙️ Averley|Averley]] with the vault open on my phone. She has made it every year I can remember and has never owned a recipe for it. Quantities are what I watched go in.

  1. About 900 g of stewing beef in large pieces, salted, dried, **browned in batches** in the heavy pot. *Don't crowd them, they'll boil.*
  2. Beef out. Two [[🍅 Onion|onions]] in thick slices into the same fat, ten minutes, scraping the bottom.
  3. A spoon of flour, a spoon of tomato purée, stirred for a minute.
  4. Beef back in. Water to cover, two bay leaves, six peppercorns, a sprig of thyme from the pot by her back door.
  5. Lid on, lowest heat, **an hour and a half**. She goes to the library carol morning during this step. I stayed and watched a pot.
  6. 150 g of pearl barley, rinsed, and [[🍅 Carrots]] cut on the diagonal. Forty minutes more.
  7. [[🍅 Potatoes]] in chunks for the last twenty-five.
  8. Salt, pepper, a splash of vinegar *to wake it up*. Parsley.

  Eaten at seven, with bread, at the table in [[🏡 House on Weir Lane|the house on Weir Lane]].

  **Cook's notes**

  For [[Agnes Castellan]]'s dish, from [[✈️ Christmas in Averley]].

  Things she said while I typed, in paraphrase:

  - It was her mother's, and before that nobody knows.
  - The barley was Dad's addition. He thought stew without it was soup.
  - She has never measured the water and does not intend to start.

  Things I noticed that she did not say:

  - She salts the beef before anything else is out of the fridge. I spent July learning that from a book.
  - The vinegar at the end. *Acid.* She has been doing it for forty years and calls it waking it up.
  - She tasted it five times and adjusted it twice.

  > [!note] For next year
  > Six portions fed four of us with enough left for Boxing Day lunch. I have not made this myself yet. I wrote it down so that I could.
gallery:
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/2. 🗄️ Reference Library/4. 🌿 Health & Body/Recipes/Agnes's beef and barley stew - Photo 1.jpg
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/2. 🗄️ Reference Library/4. 🌿 Health & Body/Recipes/Agnes's beef and barley stew - Photo 2.jpg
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
syl-icon: 🍲
Strip_Emojis: true
Ingredients:
  - "[[🍅 Carrots]]: 400g"
  - "[[🍅 Onion]]: 300g"
  - "[[🍅 Potatoes]]: 500g"
  - "[[🍅 Stewing beef]]: 900g"
  - "[[🍅 Pearl barley]]: 150g"
  - "[[🍅 Plain flour]]: 8g"
  - "[[🍅 Tomato purée]]: 16g"
  - "[[🍅 Olive oil]]: 13g"
Time: "03:00"
Servings: 6
Price: 22.0
Dashboard_Prefix: RECIPE
Dashboard_Prefix_Color: "#86efac"
Centered_Title: true
Immersive_Header: Standard
cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/2. 🗄️ Reference Library/4. 🌿 Health & Body/Recipes/Agnes's beef and barley stew Cover.png]]"
Banner: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/2. 🗄️ Reference Library/4. 🌿 Health & Body/Recipes/Agnes's beef and barley stew Banner.png]]"
created: 2025-12-24
updated: 2025-12-27
demo: true
---

```sylvics-view
EntityDashboardHero
```
