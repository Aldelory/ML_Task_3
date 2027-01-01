import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from typing import List, Tuple


def draw_cat_values(df: pd.DataFrame, features: str | List[str], figsize: Tuple[int, int]=(7, 10)):
    if isinstance(features, str):
        return sns.barplot(df[features].value_counts())
    
    plots_count = len(features)

    n_cols = int(min(plots_count, 3))
    n_rows = int(np.ceil(plots_count / 3))

    fig, ax = plt.subplots(n_rows, n_cols, figsize=figsize, squeeze=False)

    for i in range(plots_count):
        sns.barplot(df[features[i]].value_counts(), ax=ax[i // 3, i % 3])

    for j in range(plots_count, n_rows * n_cols):
        ax[j // 3, j % 3].set_visible(False)

    return fig, ax
    