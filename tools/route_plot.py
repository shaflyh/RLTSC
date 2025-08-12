import pandas as pd
import matplotlib.pyplot as plt
import xml.etree.ElementTree as ET
import numpy as np

# Load and parse the SUMO route XML file
# tree = ET.parse('environments/cologne3/cologne3.rou.xml')
tree = ET.parse('environments/jakarta/jakarta.rou.xml')
root = tree.getroot()
# Extract planned departure times
depart_times = []
for vehicle in root.iter('vehicle'):
    depart_time = float(vehicle.get('depart'))
    depart_times.append(depart_time)

# Convert to DataFrame
df = pd.DataFrame(depart_times, columns=['PlannedDepartureTime'])

# Convert seconds to 'HH' format for hours only
df['Hour'] = pd.to_datetime(df['PlannedDepartureTime'], unit='s').dt.strftime('%H')

# Group by the new 'Hour' column and count occurrences
hour_counts = df.groupby('Hour').size()

# Create time series plot
plt.figure(figsize=(12, 6))
plt.plot(hour_counts.index, hour_counts.values, marker='o', linestyle='-')
plt.title('Jumlah Kendaraan Masuk Seiring Waktu')
plt.xlabel('Waktu (Jam)')
plt.ylabel('Jumlah Kendaraan')

# Set x-axis to show each hour
plt.xticks(np.arange(24), [f"{i:02d}:00" for i in range(24)])  # Generate labels from 00:00 to 23:00

plt.grid(True)
plt.tight_layout()  # Adjust layout to make room for label rotation
plt.savefig('./tools/kendaraan.png', dpi=300)
plt.savefig('./tools/kendaraan_tp.png', dpi=300, transparent=True)
plt.show()