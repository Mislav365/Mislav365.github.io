# Guessing a hidden function in as few questions as possible

_Bachelor's thesis, University of Zagreb, 2023. C++. Original title: Optimising strategies for the game of functions using symbolic regression._

## The game

One player picks a mathematical function and keeps it secret. The other may ask for its value at a limited number of points, and from those answers has to work out what the function is. The thesis builds computer players for the guessing side and asks two things: which kind of model guesses best, and how it should choose its questions.

## Two kinds of guesser

- **Genetic programming.** A population of formulas, each a small tree of variables, constants and operations, is bred over generations. This is symbolic regression: the answer is a formula you can read.
- **A neural network.** It approximates the hidden function without ever writing it down.

Both start from a handful of points drawn at random between −10 and 10, and both are scored the same way: the smaller the mean squared error on the points seen so far, the fitter the candidate.

## Choosing the next question

A random next point wastes questions. The thesis uses active learning instead. Before asking, the model estimates, for each candidate point, how much the answer would be expected to reduce its remaining uncertainty about the function, and asks about the point that reduces it most. Choosing points this way proved more efficient than picking them at random.

## Results

A run stopped when the error fell below 0.01 for simple and logarithmic functions, and below 0.1 for high-degree polynomials.

- **Ten simple functions**, mostly straight lines. Genetic programming ended with the lower error on eight of the ten. The neural network got there in fewer generations, about 10 on average against 19.
- **Ten logarithms.** The neural network ended with the lower error on six of the ten, but it needed about 157 generations on average where genetic programming needed 22.
- **Five polynomials up to degree ten.** Genetic programming reached the looser target in 150 to 210 generations.

::: stage figure wide
![Chart: on ten logarithmic functions genetic programming needed 12 to 33 generations and the neural network 45 to 257](/images/chart-log-generations.svg)

_Generations needed on each of the ten logarithmic functions, from the thesis results._
:::

Neither model wins everywhere. Genetic programming is quicker and better on simple shapes and copes with large polynomials; the neural network is slower but often more accurate on logarithms.

::: next
[Next project: the static site generator behind this site](/site-generator.html)
[All projects](/index.html)
:::
