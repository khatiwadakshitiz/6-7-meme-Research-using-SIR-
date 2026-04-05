import pandas as pd
import matplotlib.pyplot as plt
import matplotlib as mpl

# 1. Academic Aesthetic Configuration
mpl.rcParams['figure.figsize'] = (8, 6)
mpl.rcParams['axes.spines.right'] = True
mpl.rcParams['axes.spines.top'] = True
mpl.rcParams['font.family'] = 'serif' 

# Load your data
df = pd.read_excel('6_7meme.xlsx', engine='openpyxl')
df['Day'] = pd.to_datetime(df['Day'], errors='coerce')

# --- DATA CLEANING & JUSTIFIED FILTERING ---
# 1. Remove rows with missing data
df = df.dropna(subset=['Day', 'reproduction_rate'])

# 2. FILTER: Remove mathematical artifacts (denominator instability)
# Values > 15 are excluded as stochastic noise from the exhaustion phase.
df_clean = df[df['reproduction_rate'] <= 15] 
# -------------------------------------------

# Create the plot
fig, ax = plt.subplots()

# 2. Scatter Logic: White center with colored edges
ax.scatter(df_clean['Day'], df_clean['reproduction_rate'], 
           color='white',            
           edgecolors='#003C80',     
           s=50,                     
           linewidth=1.2,            
           label='Daily $R_0$ Estimate', 
           zorder=3)

# 3. The Critical Threshold Line (Standard in Epidemiology)
ax.axhline(y=1, color='red', linestyle='--', linewidth=1.0, 
           label='Threshold ($R_0=1$)', zorder=2)

# 4. The "Research Box" Styling
ax.grid(True, linestyle='--', alpha=0.4, zorder=1) 

# --- AXIS CONTROL ---
# Keep the scale consistent with your COVID graphs for easy comparison
ax.set_ylim(-0.2, 12) 
# --------------------

ax.set_xlabel('Time (Days)', fontsize=11, fontweight='bold')
ax.set_ylabel(r'Reproduction Rate ($R_0$)', fontsize=11, fontweight='bold')
ax.set_title('Reproduction Rate ($R_0$) for "6_7" Meme', 
             fontsize=13, fontweight='bold', pad=15)

# 5. Legend Box
ax.legend(loc='upper left', frameon=True, edgecolor='black', fontsize=10)

# Format the frame (the "Box")
for spine in ax.spines.values():
    spine.set_linewidth(1.0)
    spine.set_color('black')

plt.xticks(rotation=45)
plt.tight_layout()

# Save for LaTeX insertion
plt.savefig('meme_r0_67.png', dpi=300) 
plt.show()