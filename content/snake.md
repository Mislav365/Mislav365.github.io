# Snakes that learn to play Snake

_University team project, 2022. Team of five, supervised by Prof. Domagoj Jakobović. C++ and SFML, about 3,500 lines._

## What it is

A version of Snake where the players are evolved, not programmed. Up to four snakes share one board and compete for the same apples. Each is controlled by one of three kinds of model: a neural network, a genetic programming tree, or a Cartesian genetic programming graph. A human can join with the arrow keys, and there is a reference snake that follows a Hamiltonian cycle around the board and so never crashes.

The program has two modes. In learn mode it trains a population and you can speed it up, slow it down, or save the best snake. In play mode it loads saved snakes and lets them play each other or you. A config file sets the board size, the number of snakes and the parameters of each model.

::: stage pair
![The game window: a green snake and a red snake on a black board with an apple, and a score panel showing both at 4](/images/snake-game.png)
![Diagram: seven rays leave the snake's head; one reaches an apple and one reaches another snake in the next cell](/images/snake-vision.svg)

_Left: the game, with two snakes after the same apple. Right: a diagram of what a snake sees. The solid rays report something, the dashed ones report nothing._
:::

## How a snake sees

Every AI snake looks along seven rays from its head: every direction except straight back into its own body. Each ray reports two numbers, a distance and what it found. An apple is reported however far away it is. A wall or a snake is only reported when it is in the very next cell. Those fourteen numbers are the only input a model gets, and it answers with one of three moves: straight, left or right.

## How they learn

One generation is 100 games played at once. When every snake has died, the generation manager sorts them all by score and picks the parents of the next generation, either the top few or a random draw weighted towards the top. Parents are crossed and mutated to fill the next 100 games, and it starts again.

## My part

- The base class every AI snake inherits from.
- The generation manager: running the games, ranking the snakes, selecting parents and building the next generation.
- The save format. A trained snake is written to a small text file and can be loaded straight into play mode, whichever of the three models it uses.
- The neural network model: a small network whose weights are the genes that get crossed and mutated.
- The Hamiltonian snake, the reference player that zigzags through every cell of the board in a fixed cycle.

[Source code on GitLab](https://gitlab.com/lnestic/projekt-r-zmijica)

::: next
[Next project: guessing a hidden function in as few questions as possible](/function-game.html)
[All projects](/index.html)
:::
