from __future__ import annotations
from typing import Dict, List
import pandas as pd
import matplotlib.pyplot as plt

def plot_rouge_table(rows: List[Dict], title: str = "ROUGE Scores"):
    df = pd.DataFrame(rows)
    print(df.to_string(index=False))
    ax = df.set_index("model")[["rouge1","rouge2","rougeL"]].plot(kind="bar", figsize=(8,4))
    ax.set_xlabel("Model")
    ax.set_ylabel("F1 score")
    ax.set_title(title)
    plt.tight_layout()
    return ax
