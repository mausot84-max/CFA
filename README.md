# CFA

Used to practice.

## Pairplot example

This repository includes a sample dataset (`ABC_FF.csv`) and a small script (`plot_pairplot.py`) that demonstrates how to load the data with pandas and visualize pairwise relationships using seaborn.

### Running the example

```bash
pip install pandas seaborn matplotlib
# Display an interactive window (if your environment supports it)
python plot_pairplot.py

# Or save the figure to a PNG when running in a headless environment
python plot_pairplot.py --output pairplot.png
```

The script accepts `--data` to point at a different CSV file and `--show` if you
want to both save to disk and keep the interactive window open.
