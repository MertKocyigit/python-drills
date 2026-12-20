"""Small, reusable inputs for the two worksheets."""
from pathlib import Path
import numpy as np
import pandas as pd

a = np.arange(1, 13).reshape(3, 4)
v = np.array([1, 2, 3])
z = np.array([1., np.nan, 3.])
orders = pd.DataFrame({
    "id": [1, 2, 3, 4, 5],
    "city": list("ABACB"),
    "qty": [2, 1, 3, 2, 4],
    "price": [10, 20, 30, np.nan, 15],
})
regions = pd.DataFrame({"city": list("ABD"), "region": ["north", "south", "east"]})
daily = pd.read_csv(Path(__file__).parent / "data" / "daily.csv", parse_dates=["date"])
counts = daily.incidents.to_numpy()
