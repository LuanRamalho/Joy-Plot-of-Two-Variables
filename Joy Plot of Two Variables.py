import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from joypy import joyplot

np.random.seed(42)

data = pd.DataFrame({
    "A": np.random.normal(3, 1.2, 500),
    "B": np.random.normal(7, 1.2, 500)
})

joyplot(
    data,
    overlap=1.2,
    colormap=plt.cm.Blues,
    figsize=(8, 5)
)

plt.title("Joy Plot of Two Variables")
plt.xlabel("Values")
plt.show()