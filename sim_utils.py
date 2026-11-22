"""Small helpers"""

from pathlib import Path

import numpy as np
import pandas as pd

PROJECT_ROOT = Path(__file__).parent


CFRN_FILE = PROJECT_ROOT / "data" / "CFRN.xlsx"

# Chen's Favorite Random Numbers: 0.025, 0.075, ..., 0.975 (20 values)
CFRN_VALUES = [
    0.025, 0.075, 0.125, 0.175, 0.225, 0.275, 0.325, 0.375, 0.425, 0.475,
    0.525, 0.575, 0.625, 0.675, 0.725, 0.775, 0.825, 0.875, 0.925, 0.975,
]


def load_cfrn():
    """Return Chen's Favorite Random Numbers (20 values) as a numpy array.

    If data/CFRN.xlsx exists, read the numbers from it (Sheet1, column A).
    Otherwise use the hard-coded values above.
    """
    if CFRN_FILE.exists():
        df = pd.read_excel(CFRN_FILE, sheet_name="Sheet1", header=None)
        return df[0].to_numpy()
    return np.array(CFRN_VALUES)


def make_rng(seed=542):
    """Return a numpy random generator. Python's version of Excel's rand()."""
    return np.random.default_rng(seed)
