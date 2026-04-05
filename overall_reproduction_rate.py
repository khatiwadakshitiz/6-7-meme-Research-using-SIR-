import pandas as pd
import matplotlib.pyplot as plt
import matplotlib as mpl

# 1. Academic Aesthetic Configuration
mpl.rcParams['figure.figsize'] = (8, 6)
# Ensure the "Box" by enabling all 4 spines
mpl.rcParams['axes.spines.right'] = True
mpl.rcParams['axes.spines.top'] = True
mpl.rcParams['font.family'] = 'serif' # Serif fonts are standard for journals

# Load your data
df = pd.read_csv('overall_covid.csv')
df['date'] = pd.to_datetime(df['date'], unit = 'D', origin = '1899-12-30')
df = df.dropna(subset=['date', 'reproduction_rate'])

# Create the plot
fig, ax = plt.subplots()

# 2. Scatter Logic: White center with colored edges looks sharper in print
ax.scatter(df['date'], df['reproduction_rate'], 
           color='white',            # Fills the circle with white
           edgecolors='#003C80',     # Deep blue border
           s=50,                     # Marker size
           linewidth=1.2,            # Thicker border for clarity
           label='Daily $R_0$ Estimate', 
           zorder=3)                 # Ensures dots are on top of the grid

# 3. The Critical Threshold Line (Standard in Epidemiology)
ax.axhline(y=1, color='black', linestyle='--', linewidth=1.0, 
           label='Threshold ($R_t=1$)', zorder=2)

# 4. The "Research Box" Styling
ax.grid(True, linestyle='--', alpha=0.4, zorder=1) # Light grid for readability
ax.set_xlabel(r'{dates}', fontsize=11)
ax.set_ylabel(r'{Reproduction rate ($R_0$)}', fontsize=11)
ax.set_title('Reproduction_rate for Overall Covid ($R_0$)', 
             fontsize=13, fontweight='bold', pad=15)

# 5. Legend Box
ax.legend(loc='upper right', frameon=True, edgecolor='black', fontsize=10)

# Format the frame (the "Box")
for spine in ax.spines.values():
    spine.set_linewidth(1.0)
    spine.set_color('black')

plt.xticks(rotation=45)
plt.tight_layout()

# Save for LaTeX insertion
plt.savefig('overall_r0.png', dpi=300) # dpi=300 is minimum for publication
plt.show()