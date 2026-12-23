---
type: analytics-dictionary
sylvics-up: "[[09. The Dataset]]"
cssclasses:
  - analytics-review
---

# 📖 What each column is

> [!abstract] The dictionary of the daily table
> One row a day, one column a measure. Each measure below says where it is read from and how a period sums it up.

## 🌙 Body

| Column | Measure | Unit | Per period | Read from |
|:--|:--|:--|:--|:--|
| `sleep` | **Sleep** | h | average | Daily note · Sleep |
| `sleepQ` | **Sleep quality** | /100 | average | Daily note · Sleep_Quality |
| `energy` | **Energy** | /100 | average | Daily note · Energy |
| `restoration` | **Restoration** | /100 | average | Daily note · Restoration_Score |
| `weight` | **Weight** | kg | average | Daily note · Weight |
| `calories` | **Calories** | kcal | average | Daily note · nutrition_log (cals), or Calories (days with 2+ meals logged) |
| `carbs` | **Carbs** | g | average | Daily note · nutrition_log (carbs), or Carbs (days with 2+ meals logged) |
| `fats` | **Fats** | g | average | Daily note · nutrition_log (fats), or Fats (days with 2+ meals logged) |
| `protein` | **Protein** | g | average | Daily note · nutrition_log (protein), or Protein (days with 2+ meals logged) |
| `sets` | **Training sets** | sets | total | Daily note · workout_log (one line a set) |
| `volume` | **Training volume** | kg | total | Daily note · workout_log (weight × reps) |
| `protocols` | **Protocols followed** | /day | average | Daily note · Protocols_Completed (days with any logged) |

## 🧠 Mind

| Column | Measure | Unit | Per period | Read from |
|:--|:--|:--|:--|:--|
| `rating` | **Day rating** | /10 | average | Daily note · dayRating |
| `alignment` | **Alignment** | /100 | average | Daily note · Alignment |
| `gratitude` | **Gratitude** | /100 | average | Daily note · Gratitude_Score |
| `meditation` | **Meditation** | min | total | Daily note · Meditate |
| `values` | **Values lived** | /day | average | Daily note · values_engaged |
| `affirmations` | **Affirmations said** | /day | average | Daily note · affirmations_said |
| `beliefs` | **Beliefs noticed** | count | total | Daily note · paradigms_observed + paradigms_challenged |
| `words` | **Words written** | words | total | Daily note · daily_summary |
| `moodShift` | **Mood shift in sessions** | pts | average | Mental health notes · Mood_After − Mood_Before |

## 🌱 Habits

| Column | Measure | Unit | Per period | Read from |
|:--|:--|:--|:--|:--|
| `habitRate` | **Habits done** | % | average | Daily note · habits (completed) |
| `habitsDone` | **Habits ticked** | /day | average | Daily note · habits (completed) |
| `intensity` | **Habit intensity** | /100 | average | Daily note · habits (intensity of the done ones) |
| `shutdown` | **Evening shutdown** | % | average | Daily note · shutdown (completed) |

## ⏱️ Work & Time

| Column | Measure | Unit | Per period | Read from |
|:--|:--|:--|:--|:--|
| `tasksDone` | **Tasks completed** | count | total | Task notes · completed-date |
| `workHours` | **Time on projects** | h | total | Project and work notes · Time_Logs |
| `meetingMin` | **Meetings** | min | total | Meeting notes · Date + Duration |
| `goalsDone` | **Goals achieved** | count | total | Goal notes · Achieved_Date |
| `published` | **Pieces published** | count | total | Content notes · Publish_Date (Status published) |
| `views` | **Views** | count | total | Content notes · Views, on the publish date |

## 💶 Money

| Column | Measure | Unit | Per period | Read from |
|:--|:--|:--|:--|:--|
| `spent` | **Spent** | € | total | Daily note · ledger (type expense) |
| `earned` | **Earned** | € | total | Daily note · ledger (type income) |
| `saved` | **Moved to savings** | € | total | Daily note · ledger (type transfer) |
| `upkeep` | **Spent on the home** | € | total | Home project notes · Actual_Cost, on the Start_Date |

## 🤝 People

| Column | Measure | Unit | Per period | Read from |
|:--|:--|:--|:--|:--|
| `people` | **People seen** | count | average | Daily note · contacts |
| `events` | **Events attended** | count | total | Event notes · Date |
| `visits` | **Visits and sessions** | count | total | Place, club and service notes · Session_Logs |
| `away` | **Days travelling** | count | total | Trip notes · Departure to Return |
| `eventEnergy` | **Energy from events** | pts | average | Event notes · Energy_Delta |
| `service` | **Time giving** | h | total | Service notes · Date + Duration_Hours |

## 📚 Learning

| Column | Measure | Unit | Per period | Read from |
|:--|:--|:--|:--|:--|
| `learnHours` | **Time learning** | h | total | Course and source notes · Time_Logs |
| `notesMade` | **Notes created** | count | total | Every note outside the journal · created |
| `practice` | **Skill practice** | h | total | Skill and hobby notes · Log (hours) |
| `reviews` | **Lectures reviewed** | count | total | Lecture notes · SRS_History (one per review date) |
| `booksDone` | **Books finished** | count | total | Book notes · Date_finished |
| `curiosity` | **Curiosities noted** | count | total | Exploration notes · Curiosity_Log |
| `watched` | **Films and shows** | count | total | Film and show notes · Date_Watched |


An empty cell means nothing was recorded that day. A 0 means the day was recorded and the count was zero.
Each row's `note` is the daily note the values were read from.
