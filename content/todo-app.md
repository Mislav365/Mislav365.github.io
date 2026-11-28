# A to-do app that plays like a role-playing game

_Personal project, still in development. React Native with Expo, TypeScript, Zustand and Jest. About 29,000 lines._

Each task carries a reward: experience points and coins. Completing it adds experience to the stats and skills it is linked to (the app starts you with Body, Mind and Soul), and they level up along a curve you can configure.

_The screenshots on this page were captured from the web build with sample data._

## Tasks and rewards

A task has a priority, a difficulty, due and start dates, subtasks and repeat rules. You choose which stats and skills it feeds, and the app suggests the reward from the priority and difficulty. Ticking it off plays the reward: bars fill, coins count up.

Tasks can repeat by start date, by due date or on specific dates, and a repeating task keeps a streak that resets when you miss an occurrence. The list can be filtered, sorted and grouped by task list, skill or stat. Several tasks can be edited at once, a deleted task can be brought back from an undo prompt, and a task you create often can be saved as a template.

The status screen is the character sheet. It shows an overall level, each stat and skill with its progress to the next level, and a showcase for achievements you want to display. With the full game on, experience earned by a skill also flows into the stats that skill is linked to, so practising guitar raises Guitar, Mind and Soul together.

::: stage shots
![The task list: guitar practice tasks, each showing its experience and coin rewards](/images/app-tasks.jpg)
![The new task form with stats, skills, priority and difficulty](/images/app-task-form.jpg)
![The reward banner after finishing a task, showing experience added to Mind, Soul and Guitar](/images/app-reward.jpg)
![The status screen with overall level, three stats and the Guitar skill](/images/app-status.jpg)

_The task list, creating a task, the reward banner, and the status screen it feeds._
:::

## Quests and skills

A skill comes with a pool of quests. Setting one up deals you a starter routine, and you can reroll any task you don't want. After that the quest board draws a daily, weekly or monthly quest whenever you ask, picking ones that fit your current level. Everything lands on the calendar.

The pool can come from any chatbot. The app writes a prompt for you to copy; the chatbot interviews you about your goal and level and answers with batches of quests, and you paste them back in. Each quest carries the skill level it suits, so the pool works as a ladder: the board only deals quests within reach of your current level, and harder ones open up as the skill grows. Importing the same batch twice does not create duplicates.

The calendar has a month view with a marker on each day that has tasks, and a day view on a timeline. Finished tasks stay visible, struck through.

::: stage shots
![Setting up the Guitar skill: six starter tasks, each of which can be rerolled](/images/app-routine-setup.jpg)
![The quest board: choose a cadence and a focus, then draw a quest](/images/app-quest-board.jpg)
![The calendar's month view with dots on days that have tasks](/images/app-calendar-month.jpg)
![The calendar's day view with completed tasks](/images/app-calendar.jpg)

_Setting up a skill, the quest board, and the calendar by month and by day._
:::

## Achievements

Achievements are yours to define. Each has a reward and any number of unlock conditions: completions of one task, a streak, total tasks done, active days, a level reached, coins or items. With conditions, an achievement tracks its own progress and unlocks itself.

The reward can be coins, experience for chosen stats and skills, or both. A condition can unlock once or repeat every so many completions, and when an achievement has several conditions they must all hold at once. An achievement with no conditions is one you mark complete by hand. Achievements are grouped into categories, each showing how many you have unlocked, and setting up a skill adds its own milestones.

::: stage shots three
![The achievements list with progress bars and coin rewards](/images/app-achievements.jpg)
![The new achievement form with a reward and one unlock condition](/images/app-achievement-form.jpg)
![Choosing a condition type: total tasks completed, ten times](/images/app-condition.jpg)

_Achievements with their progress, creating one, and choosing its unlock condition._
:::

## The shop

Coins are for spending. You stock the shop yourself with rewards that mean something to you, set a price and an optional stock limit, and buy them when you have earned enough. Purchases go to your inventory.

An item and its shop listing are separate things. You define an item once, with a name, a description and an emoji or picture, and then list it at whatever price and stock you like. The idea is to tie real rewards to real work: an evening off costs coins, and coins only come from finished tasks.

::: stage shots three
![The shop with one listing, Movie night, priced at 50 coins](/images/app-shop.jpg)
![The purchase confirmation for Movie night](/images/app-purchase.jpg)
![The inventory holding one Movie night, with 23 coins left](/images/app-inventory.jpg)

_A reward in the shop, buying it, and the inventory afterwards._
:::

## Statistics and navigation

The statistics screen keeps streaks, completions, coins earned and spent, focus time and a daily mood check-in, with charts over the last week and month.

Once a day the app asks how yesterday went on a five-point scale and plots the answers next to your completions. Experience is charted per stat and per skill over thirty days. The side drawer reaches every section, and backup and restore writes everything to a single file.

::: stage shots three
![The statistics screen: streaks, completions, coins and a chart of the last seven days](/images/app-statistics.jpg)
![The side drawer with every section of the app](/images/app-drawer.jpg)
![The settings screen with switches for task rewards, stats and skills, and the levelling curve](/images/app-settings.jpg)

_Statistics, the side drawer, and the settings that control the game._
:::

## Ten themes

The appearance screen offers ten colour themes, dark and light, and previews each one on a small mock-up of the app before you choose. A theme changes the whole interface, not only an accent colour.

::: stage shots three
![The appearance screen with ten themes and a live preview](/images/app-appearance.jpg)
![The task list in the Forest theme](/images/app-theme-forest.jpg)
![The status screen in the Light theme](/images/app-theme-light.jpg)

_The theme picker with its live preview, then the Forest and Light themes._
:::

## Or no game at all

Not everyone wants points. Task rewards, stats and skills each have their own switch. With rewards off the app becomes a plain to-do list: the reward lines disappear and so do the status and shop tabs. Nothing is deleted, so switching back on picks up where you left off.

The switches can be mixed. Stats without skills gives a few broad attributes, skills without stats tracks only specific abilities, and both together is the full game. The levelling curve is a setting too: linear, where each level costs a fixed amount more than the last, or progressive, where levels are cheap at first and expensive later. Reward animations and sounds can be turned off separately.

::: stage shots three
![The task list with rewards switched off: no experience or coins, and only three tabs](/images/app-plain.jpg)

_The same tasks with rewards switched off._
:::

## Plans written by a language model

A goal wizard asks what you want to achieve, how experienced you are and how much time you have. The app sends that to a language model and asks for a routine: tasks, cadence, and achievements to aim for. Without an API key it falls back to built-in templates.

Two decisions keep this reliable. The model must answer in a fixed JSON structure, so the reply always parses. And the model never picks reward numbers. It only rates each task's priority and difficulty, and the app derives experience and coins from those, then clamps every value before anything reaches the store. An optional slower mode has the model research established methods for the goal first.

## How it is built

All state lives in one Zustand store that is saved to the device. The saved data has a version number and a migration function, and backup import runs through the same migrations, so an old backup still loads after the data format changes.

The logic for rewards, levels, repeats, quests and achievements is kept in plain functions outside the screens. That is what the 271 tests cover.

## What comes next

The app works today as a single-device, offline app. Three things are planned.

- **Accounts and sync.** Sign in on the phone and on the web and see the same data on both, with backups kept on the account instead of in a file you export by hand.
- **Voice commands.** Creating and completing tasks, setting up achievements and the rest of the everyday actions by voice. This still needs work before it is usable.
- **A social side.** Further out: linking up with people working on the same skills, at a similar level or nearby, to take on quests together and share progress.

::: next
[Next project: finding the equation behind a curve](/implicit-sr.html)
[All projects](/index.html)
:::
