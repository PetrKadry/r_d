# Import necessary libraries
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
#import plotly.express as px

PATH_POS = "robot_imu_comparison/R1.csv"
# Load the dataset
dataset_pozice = pd.read_csv(PATH_POS)

# Rename columns for easier access
dataset_pozice.rename(
    columns={
        "Speed In Current Wobj": "Speed",
        "Orientation Speed In Current Wobj": "Orient_Speed",
        "Maximum Linear Acceleration In World": "Max_Acc",
        r"Orientation\Q1 In Current Wobj": "Q1",
        r"Orientation\Q2 In Current Wobj": "Q2",
        r"Orientation\Q3 In Current Wobj": "Q3",
        r"Orientation\Q4 In Current Wobj": "Q4",
        r"Position\X Position In Current Wobj": "Pos_X",
        r"Position\Y Position In Current Wobj": "Pos_Y",
        r"Position\Z Position In Current Wobj": "Pos_Z",
    },
    inplace=True,
)

# Set variables for plotting
#x_axis = "cement"
x_axis = "Pos_X"
y_axis = "Pos_Y"
z_axis = "Pos_Z"
hue = "Time"

# -------------------------------
# 1. Visualization using Seaborn
# -------------------------------

# vizualizace trjektrie v jednotlivych osach
plt.figure(figsize=(10, 6))
sns.set_theme(style="whitegrid")
sns.lineplot(data=dataset_pozice[["Pos_X", "Pos_Y", "Pos_Z"]], palette="tab10", linewidth=2.5)


# Scatter plot: X vs Y, colored by Z
plt.figure(figsize=(8, 6))
sns.scatterplot(data=dataset_pozice, x=x_axis, y=y_axis, hue=z_axis, palette="Spectral")
sns.set_style("dark")
sns.despine()
plt.title("Zaznam polohy drahy")
plt.show()


def hello(hi: str):
    print(f"Hello {hi}!")
