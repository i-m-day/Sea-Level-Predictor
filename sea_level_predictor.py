import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Read data from file
    df = pd.read_csv("epa-sea-level.csv")

    # Create scatter plot
    plt.figure(figsize=(8, 4))
    plt.scatter(df['Year'], df['CSIRO Adjusted Sea Level'], alpha=0.7)

    # Create first line of best fit
    x1 = df['Year'].values
    y1 = df['CSIRO Adjusted Sea Level'].values

    res1 = linregress(x1, y1)
    slope1, intercept1, r_value1, p_value1, std_err1 = res1
    all_years1 = np.arange(x1.min(), 2051)
    line1 = slope1 * all_years1 + intercept1

    plt.plot(all_years1, line1, color='blue', label='Forecast1')

    # Create second line of best fit
    x2 = df[df['Year'] > 1999]['Year'].values
    y2 = df[df['Year'] > 1999]['CSIRO Adjusted Sea Level'].values
    res2 = linregress(x2, y2)
    slope2, intercept2, r_value2, p_value2, std_err2 = res2
    all_years2 = np.arange(x2.min(), 2051)
    line2 = slope2 * all_years2 + intercept2

    plt.plot(all_years2, line2, color='red', label='Forecast2')

    # Add labels and title
    plt.xlabel("Year")
    plt.ylabel("Sea Level (inches)")
    plt.title("Rise in Sea Level")
    
    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()