::: hero
::: intro
# Machine learning and software projects

I'm Mislav Jelić, a computer engineer from Zagreb. My own projects are mostly evolutionary computation: searches that breed equations, game-playing agents and small programs until one of them works. Around that I do full-stack and mobile development, including two years as a student developer at Ericsson Nikola Tesla.

_I work in Python, C++, TypeScript and Java, with React and React Native, PostgreSQL and Docker._

:::
::: stage curves
![Circle: noisy points and the recovered curve](/images/curve-circle.svg)
![Hyperbola: noisy points and the recovered curve](/images/curve-hyperbola.svg)
![The curve xy = 1: noisy points and the recovered curve](/images/curve-rational.svg)
![A trigonometric curve: noisy points and the recovered curve](/images/curve-trig.svg)
![A cubic curve: noisy points and the recovered curve](/images/curve-poly-mixed.svg)

_Five equations my genetic programming search recovered, each from 500 noisy points. Grey is the data, red is the equation it found._
:::
:::

::: project #todo
::: text
## A to-do app that plays like a role-playing game

_Personal project, still in development. React Native, TypeScript._

Finishing a task earns experience and coins. Experience levels up the skills the task belongs to, coins buy rewards you define yourself, and a quest board deals out daily, weekly and monthly quests. Every part of the game can be switched off, down to a plain to-do list. About 29,000 lines, with 271 automated tests.

[See the whole app](/todo-app.html)
:::
::: stage shots three
![The task list with experience and coin rewards on each task](/images/app-tasks.jpg)
![The reward banner after finishing a task](/images/app-reward.jpg)
![The status screen with levels for stats and skills](/images/app-status.jpg)
:::
:::

::: project flip #thesis
::: text
## Finding the equation behind a curve

_Master's thesis, 2026. Python._

Symbolic regression normally looks for a formula of the form y = f(x). A circle has no such formula, so I worked on the harder version: finding an implicit equation F(x, y) = 0 from points alone. I wrote the fitness function that makes this work for two kinds of genetic programming, then benchmarked them against five established tools on ten curves.

[Read how it works and where it fails](/implicit-sr.html)
:::
::: stage figure wide
![A benchmark result on the folium of Descartes: the recovered curve follows the long arm but cuts through the loop](/images/plot-gap-folium.svg)

_One finding from the benchmark: this result scores R² = 0.999986, and the curve is plainly wrong._
:::
:::

::: project #snake
::: text
## Snakes that learn to play Snake

_University team project, 2022. C++._

Up to four snakes on one board, each controlled by a model that was evolved, not programmed: a neural network, a genetic programming tree or a Cartesian genetic programming graph. I wrote the base class for the AI snakes, the manager that runs and breeds each generation, the save format for trained snakes, the neural network model and the Hamiltonian snake.

[Read how the snakes see and learn](/snake.html)
:::
::: stage pair
![The game window: a green snake and a red snake on a black board with an apple, and a score panel showing both at 4](/images/snake-game.png)
![Diagram: seven rays leave the snake's head; one reaches an apple and one reaches another snake in the next cell](/images/snake-vision.svg)

_The game, and a diagram of the seven rays a snake sees along._
:::
:::

::: project flip #chess
::: text
## Backend for a chess club's training site

_University team project. Java, Spring Boot._

A web application for a chess club: coaches schedule trainings and tournaments, members sign up, and everyone gets a daily tactic to solve. I built most of the backend, a REST API in layers of controllers, services and repositories with token-based login. Admins, coaches, members and guests each see and can do different things.

The daily tactic checks a member's moves against the solution and awards points on a leaderboard. Members can rate a puzzle or report a mistake in its solution, and a coach reviews each report. The backend also keeps the club's news and its membership fees, including who has not paid.
:::
::: stage figure wide
![The daily tactic page: a chess board behind a dialog for rating the puzzle and reporting an error in its solution](/images/chess-daily-tactic.png)

_The daily tactic after a wrong answer, with the form to rate the puzzle or report an error. The interface is in Croatian; a teammate built the front end._
:::
:::

::: project #bachelor
::: text
## Guessing a hidden function in as few questions as possible

_Bachelor's thesis, 2023. C++._

One player picks a function, the other may ask for its value at a few points and has to work out what it is. I built two guessers, one using genetic programming and one a neural network, and had them choose their own questions with active learning: each asks about the point whose answer should teach it the most.

[Read how the two compared](/function-game.html)
:::
::: stage figure wide
![Chart: on ten logarithmic functions genetic programming needed 12 to 33 generations and the neural network 45 to 257](/images/chart-log-generations.svg)

_Generations each model needed on ten logarithmic functions._
:::
:::

::: small #smaller
::: lead
## Smaller projects

_Everything here except the ESP32 build started as a guided project on Boot.dev._
:::
::: list
::: item
### Clap-controlled music on an ESP32

A university team project. A microcontroller picks up claps and tells a music application what to do. One of several ESP32 hardware builds.
:::
::: item
### Static site generator

Python. It turns Markdown into HTML and builds this site. [How it works](/site-generator.html)
:::
::: item
### Command-line coding agent

Python. It gives a language model four tools (list files, read a file, write a file, run a Python file) and lets it work in a loop until the task is done.
:::
::: item
### Pokédex for the terminal

TypeScript. A small interactive shell over a public web API, with a response cache and tests.
:::
::: item
### Asteroids clone

Python with pygame.
:::
:::
:::
