from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

folder = Path(__file__).resolve().parent / "reports"
colors = ["#087e79", "#c35c30", "#365da7"]

plots = [
    ('before', ['empty_pct'], 'bar', '9 полей с наибольшей долей пропусков, %'),
    ('before', ['unique'], 'bar', 'Уникальные значения'),
    ('after', ['empty_pct'], 'bar', 'Пропуски после проверки, %')
]
for number, (name, columns, kind, title) in enumerate(plots, 1):
    table = pd.read_csv(folder / (name + ".csv"))
    if name == "test":
        table = table.tail(48)
    fig, ax = plt.subplots(figsize=(10, 4.3), layout="constrained")
    ax.set_title(title, loc="left", pad=15, fontsize=16, color="#14344d", weight="bold")
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0, pad=7, colors="#29445b", labelsize=11)
    labels = table.iloc[:, 0].astype(str).tolist()
    if kind == "bar":
        values = table[columns[0]].head(9)
        bars = ax.barh(range(len(values)), values, color=colors[0], height=.58)
        ax.set_yticks(range(len(values)), labels[:9])
        ax.invert_yaxis()
        ax.bar_label(bars, labels=[f"{v:,.2f}".rstrip("0").rstrip(".") for v in values], padding=6, fontsize=11)
        ax.margins(x=.18)
        ax.set_xticks([])
    else:
        for column, color in zip(columns, colors):
            ax.plot(range(len(table)), table[column], color=color, label=column, lw=2.5)
        step = max(1, (len(labels)+6)//7)
        ax.set_xticks(range(0, len(labels), step), [s[:16] for s in labels[::step]], rotation=20, ha="right")
        ax.grid(axis="y", alpha=.23)
        if len(columns)>1:
            ax.legend(frameon=False, ncol=len(columns))
    fig.savefig(folder / f"chart{number}.png", dpi=130)
    plt.close(fig)
