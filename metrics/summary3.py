import matplotlib.pyplot as plt
import importlib
import argparse
import os
import pandas as pd
import numpy as np

# Create an argument parser
parser = argparse.ArgumentParser(description="Read CSV and XML files for a given map.")
parser.add_argument("--map", required=True, help="The name of the map.")

# Parse the arguments
args = parser.parse_args()
map_name = args.map

# List of attribute names
metrics = ['avg_timeLoss', 'avg_duration', 'avg_waitingTime', 'avg_queue']

# Dictionary to store the imported attributes
results = {}

# Loop through each attribute name and import the corresponding module
for attr in metrics:
    module = importlib.import_module(f'{map_name}.{attr}')
    attribute_name = attr.split('_')[1]
    results[attribute_name] = getattr(module, attribute_name)

# Prepare DataFrames for mean, standard deviation, and coefficient of variation
df_means = pd.DataFrame(columns=list(results.keys()))
df_stds = pd.DataFrame(columns=list(results.keys()))
df_cvs = pd.DataFrame(columns=list(results.keys()))  # Coefficient of Variation DataFrame

# Calculate average, standard deviation, and coefficient of variation for each result
for metric, values in results.items():
    sorted_keys = sorted(values.keys())
    sorted_values = {key: values[key] for key in sorted_keys}
    for idx, (file_name, values) in enumerate(sorted_values.items()):
        if file_name[-5:] == "_yerr":
            continue
        agent_name = file_name.split('-')[-1]
        avg_value = np.mean(values)
        std_dev = np.std(values)
        coef_var = (std_dev / avg_value) * 100 if avg_value != 0 else 0  # Calculate CoV as percentage
        if agent_name not in df_means.index:
            df_means.loc[agent_name] = [np.nan] * len(metrics)
            df_stds.loc[agent_name] = [np.nan] * len(metrics)
            df_cvs.loc[agent_name] = [np.nan] * len(metrics)
        df_means.at[agent_name, metric] = avg_value
        df_stds.at[agent_name, metric] = std_dev
        df_cvs.at[agent_name, metric] = coef_var

# Display DataFrames
print("Average Values:")
print(df_means)
print("\nStandard Deviations:")
print(df_stds)
print("\nCoefficient of Variation (%):")
print(df_cvs)

# Save the DataFrames to an Excel file with different sheets
save_dir = os.path.join('metrics', map_name, 'summary.xlsx')
with pd.ExcelWriter(save_dir, engine='openpyxl') as writer:
    df_means.to_excel(writer, sheet_name='Averages')
    df_stds.to_excel(writer, sheet_name='Standard Deviations')
    df_cvs.to_excel(writer, sheet_name='Coefficient of Variation')
