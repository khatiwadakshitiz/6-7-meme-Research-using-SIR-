import pandas as pd 
import matplotlib.pyplot as plt
import matplotlib as mpl

# Clean the graph aesthetics
mpl.rcParams['axes.spines.right']= False
mpl.rcParams['axes.spines.top']= False

# Target the file 
df = pd.read_excel('6_7meme.xlsx', engine = 'openpyxl')

# 1. Convert to actual datetime objects
# errors='coerce' turns the empty/broken rows into 'NaT' (Not a Time)
df['Day'] = pd.to_datetime(df['Day'], errors='coerce')

# 2. FIX: Remove any rows where 'Day' is missing/NaN 
# This stops the "TypeError: value must be str or bytes, not float"
df = df.dropna(subset=['Day'])

plt.figure(figsize = (10,6))

# Plot lines
plt.plot(df['Day'], df['normalized_S'], color = '#008000', linewidth = 2, label = 'Susceptible (S)')
plt.plot(df['Day'], df['normalized_I'], color = '#FF0000', linewidth = 2, label = 'Infectious (I)')
plt.plot(df['Day'], df['normalized_R'], color = '#FFDE57', linewidth = 2, label = 'Removal (R)')

# Labels 
plt.xlabel('Date (Nov 2025 - Jan 2026)', fontsize = 12, fontweight = 'bold')
plt.ylabel('Normalized SIR', fontsize = 12, fontweight = 'bold')
plt.title('SIR Graph for 6_7 Meme', fontsize = 14, pad = 20)

# Legends - Adjusted anchor to keep it inside the plot
plt.legend(frameon = False, loc = 'upper left', bbox_to_anchor = (0.02, 0.92))

# Handling x-axis date rotation
plt.xticks(rotation = 45)
plt.tight_layout()
#saving the figure 
plt.savefig('graphs_python/6_7meme.png')
plt.show()