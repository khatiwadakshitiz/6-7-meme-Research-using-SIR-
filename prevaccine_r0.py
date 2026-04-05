import pandas as pd
import matplotlib.pyplot as plt
import matplotlib as mpl

# 1. Academic Aesthetic Configuration
mpl.rcParams['figure.figsize'] = (8, 6)
mpl.rcParams['axes.spines.right'] = True
mpl.rcParams['axes.spines.top'] = True
mpl.rcParams['font.family'] = 'serif'

# Load your data
df = pd.read_csv('prevaccine_covid.csv')
df['date'] = pd.to_datetime(df['date'], unit='D', origin='1899-12-30')

# --- DATA CLEANING & JUSTIFIED FILTERING ---
# 1. Remove rows with missing data
df = df.dropna(subset=['date', 'Reproduction rate '])

# 2. FILTER: Remove mathematical artifacts (denominator instability)
# Values > 15 are excluded as stochastic noise from the exhaustion phase.
df_clean = df[df['Reproduction rate '] <= 15] 
# -------------------------------------------

# Create the plot
fig, ax = plt.subplots()

# 2. Scatter Logic: White-fill markers for high-density clarity
ax.scatter(df_clean['date'], df_clean['Reproduction rate '], 
           color='white', 
           edgecolors='#003C80', 
           s=40,                     
           linewidth=0.8,            
           alpha=0.7,                
           label='Daily $R_0$ Estimate', 
           zorder=3)

# 3. The Critical Threshold Line (Standard in Epidemiology)
ax.axhline(y=1, color='red', linestyle='--', linewidth=1.2, 
           label='Threshold ($R_0=1$)', zorder=2)

# 4. The "Research Box" Styling
ax.grid(True, linestyle='--', alpha=0.3, zorder=1)

# --- AXIS CONTROL ---
# Zooming in on the biologically/digitally relevant range
ax.set_ylim(-0.2, 12) 
# --------------------

ax.set_xlabel('Date', fontsize=11, fontweight='bold')
ax.set_ylabel(r'Reproduction Rate ($R_0$)', fontsize=11, fontweight='bold')
ax.set_title('Reproduction Rate for PreVaccine Covid($R_0$)', 
             fontsize=13, fontweight='bold', pad=15)

# 5. Legend Box
ax.legend(loc='upper right', frameon=True, edgecolor='black', fontsize=10)

# Format the frame (The "Box")
for spine in ax.spines.values():
    spine.set_linewidth(1.0)
    spine.set_color('black')

plt.xticks(rotation=45)
plt.tight_layout()

# Save for LaTeX insertion
plt.savefig('graphs_python/pre_r0_final.png', dpi=300)
plt.show()