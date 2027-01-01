## A two-input calculation

Let the output be **Y = 10 A + B**. Assume independent inputs with standard deviations of 0.01 for A and 1 for B. The slope for A is ten times the slope for B. Yet their contributions to variance are (10 × 0.01)² = 0.01 and 1² = 1.

The total variance is 1.01. B accounts for 1 / 1.01, about **99%**. This ranking depends on both the equation and the assumed input distributions.

## Where the calculation stops working

Correlated inputs add a covariance term. Interactions can make a slope depend on the other input. In those cases, varying one parameter at a time around a single fit need not identify what drives variation across the full range. See [practical identifiability](practical-identifiability.html).

## References

- [Saltelli et al. (2019). Why so many published sensitivity analyses are false.](https://www.sciencedirect.com/science/article/pii/S1364815218302822)
