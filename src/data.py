import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from typing import List, Tuple, Literal, Dict, Callable


def count_rows_by_cols(plots_count: int, count_col: int=3) -> Tuple[int, int]:
    return int(min(plots_count, count_col)), int(np.ceil(plots_count / count_col))


def draw_values(df: pd.DataFrame, kind: Literal['cat', 'num'], features: str | List[str], figsize: Tuple[int, int]=(7, 10)):
    plotters: Dict[str, Callable] = {
        'cat': lambda series, ax: sns.barplot(series.value_counts(), ax=ax),
        'num': lambda series, ax: sns.boxplot(series, ax=ax)
    }

    if isinstance(features, str):
        return plotters[kind](df[features], None)

    plots_count = len(features)
    n_cols, n_rows = count_rows_by_cols(plots_count)

    fig, ax = plt.subplots(n_rows, n_cols, figsize=figsize, squeeze=False)

    for i in range(plots_count):
        plotters[kind](df[features[i]], ax[i // n_cols, i % n_cols])

    for j in range(plots_count, n_rows * n_cols):
        ax[j // n_cols, j % n_cols].set_visible(False)

    return fig, ax
    
