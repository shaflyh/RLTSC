import pandas as pd
import matplotlib.pyplot as plt

# Membaca data dari file CSV
data = pd.read_csv('epsilon_values.csv')

# Memplot data
plt.figure(figsize=(10, 5))
plt.plot(data['Step'], data['Epsilon'], linestyle='-', color='b')
plt.title('Plot of Epsilon Values Over Steps')
plt.xlabel('Step')
plt.ylabel('Epsilon')
plt.grid(True)
plt.savefig('./epsilon.png', dpi=300, transparent=True)
plt.show()