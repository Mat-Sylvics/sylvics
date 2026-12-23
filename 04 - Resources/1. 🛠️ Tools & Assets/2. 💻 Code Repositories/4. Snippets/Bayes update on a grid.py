# How sure should I be after this little data? A prior, the data, a posterior you can see.
import numpy as np
import matplotlib.pyplot as plt

rates = np.linspace(0, 1, 101)              # 1. a hundred candidate rates
prior = np.ones_like(rates)                  # 2. flat to begin with; change it and run again
prior /= prior.sum()

successes, tries = 7, 10                     # the data
likelihood = rates**successes * (1 - rates)**(tries - successes)   # 3. how likely the data, if each rate were true

posterior = prior * likelihood               # 4. multiply
posterior /= posterior.sum()                 # 5. make it sum to one

plt.plot(rates, prior, color="#9a9a9a", label="prior")
plt.plot(rates, posterior, color="#1f6f8b", label=f"after {successes} in {tries}")
plt.xlabel("rate"); plt.yticks([]); plt.legend(frameon=False)
plt.show()                                   # 6. a hill around 0.7, and wide
