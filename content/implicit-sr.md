# Finding the equation behind a curve

_Master's thesis, University of Zagreb, 2026. Python with DEAP, PySR, Operon and Streamlit. About 6,800 lines._

## The problem

Symbolic regression searches for a formula that fits data. Almost every tool assumes the answer looks like y = f(x): one output for each input. Closed and self-crossing curves break that assumption. A circle has two y values for most x values, so the honest description is an implicit equation, F(x, y) = 0.

Searching for F is harder than it sounds, because the search can cheat. F = 0 everywhere fits any data perfectly. So does any expression that is merely very flat near the points.

## What I built

- A fitness function for implicit equations, shared by two search methods I implemented: tree-based genetic programming and Cartesian genetic programming (CGP).
- A benchmark of ten curves, from a circle and a hyperbola to the folium of Descartes and the lemniscate of Bernoulli. Each is 500 points with noise added.
- Wrappers that run five existing tools on the same data for comparison: PySR, Operon, BSR, DSR and SBP-GP. Three of them need conflicting dependencies, so each runs in its own environment.
- A Streamlit app to pick a curve and methods, set parameters, run them and compare the results side by side.

## The fitness function

My first version divided the squared error by the size of the gradient. The search found the loophole at once: an expression such as exp(exp(x²)) has a gradient so large that the ratio drops to zero however badly it fits.

The version that works compares directions instead of sizes. The curve through any point has a tangent. I estimate that tangent from each point's nearest neighbours, then score a candidate equation by how well its own level curve lines up with it. The score at each point lies between 0 and 1, so no single point can dominate it and a huge gradient earns nothing. A second term measures how far the points are from the candidate's curve, and candidates that are flat at more than half the points are rejected outright. The idea of matching derivatives comes from Schmidt and Lipson's 2009 paper on implicit equations.

## What worked and what didn't

CGP recovered five of the ten curves in their simplest form:

- Circle, true equation x² + y² = 4: found x² + y² = 3.994
- Hyperbola, x² − y² = 1: found (y + x)(y − x) = −0.994
- xy = 1: found xy = 1.009
- sin x + cos y = 1: found sin x + cos y = 0.999
- x²y + xy² = 6: found (y + x)yx = 6.001

::: stage figure wide
![CGP on the hyperbola: the recovered curve lies on the true curve](/images/plot-cgp-hyperbola.svg)

_CGP on the hyperbola. The recovered equation, (y + x)(y − x) = −0.994, lies on top of the true curve._
:::

It did not recover the ellipse, the folium or the lemniscate. On those it settled on equations that pass near the points but have the wrong shape.

## A good score on a wrong curve

Some of the comparison tools fit F as a surface over the whole plane and take the zero level as the curve. Their usual scores then describe the surface, not the curve. Below, Operon scores R² = 0.999986 on the folium while the curve it actually draws misses the loop. Its error measured on the curve is 5.7 times the noise in the data.

::: stage figure wide
![Operon on the folium: the recovered curve follows the long arm but cuts through the loop](/images/plot-gap-folium.svg)

_Operon on the folium of Descartes: R² = 0.999986, and a curve that is visibly wrong._
:::

To catch this I added a metric that compares the two curves directly. It measures how far the predicted curve strays from the true one, and how much of the true one it fails to cover, and reports the two separately. Extra branches and missing pieces both show up.

::: next
[Next project: snakes that learn to play Snake](/snake.html)
[All projects](/index.html)
:::
