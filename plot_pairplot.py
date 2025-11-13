import pathlib

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


def main() -> None:
    data_path = pathlib.Path(__file__).with_name("ABC_FF.csv")
    df = pd.read_csv(data_path, parse_dates=True, index_col=0)
    sns.pairplot(df)
    plt.show()


if __name__ == "__main__":
    main()
