import pandas as pd
import matplotlib.pyplot as plt
import matplotlib as mpl

# --- 1. Aesthetic Configuration ---
mpl.rcParams['axes.spines.right'] = False
mpl.rcParams['axes.spines.top'] = False
plt.figure(figsize=(12, 7))

# --- 2. Load Data ---
# Using your specific column name 'normalized_I'
df_overall = pd.read_csv('overall_covid.csv')
df_pre = pd.read_csv('prevaccine_covid.csv')
df_post = pd.read_csv('postvaccine_covid.csv')

# --- 3. Alignment Logic ---
# This ensures both phases start at the same 'Relative Day 0' for a fair race
def get_timeline(df):
    return range(len(df))

# --- 4. Plotting ---
# Overall Trend (Dashed background)
plt.plot(get_timeline(df_overall), df_overall['normalized_I'], 
         label='Total Pandemic Timeline (Reference)', color='black', linestyle='--', alpha=0.3)

# Phase 1: Pre-Vaccine
plt.plot(get_timeline(df_pre), df_pre['normalized_I'], 
         label='Phase I: Pre-Vaccine ($R_0 \approx 2.81$)', color='blue', linewidth=2.5)

# Phase 2: Post-Vaccine
plt.plot(get_timeline(df_post), df_post['normalized_I'], 
         label='Phase II: Post-Vaccine ($R_0 \approx 9.93$)', color='orange', linewidth=2.5)

# --- 5. Formatting & Zoom ---
plt.title('Biological Viral Velocity: Pre-Vaccine vs. Post-Vaccine (Omicron)', fontsize=15, fontweight='bold', pad=20)
plt.xlabel('Days Since Phase Onset', fontsize=12, fontweight='bold')
plt.ylabel('Proportion of Population Infected ($I$)', fontsize=12, fontweight='bold')

# Y-Axis Zoom: 0.4 allows us to see the detail of the blue curve 
# which would otherwise look flat compared to the Omicron peak.
plt.ylim(-0.01, 0.4) 
plt.xlim(0, 150) 

# Add a light grid for academic precision
plt.grid(axis='y', linestyle=':', alpha=0.6)

plt.legend(frameon=False, loc='upper right', fontsize=11)

plt.tight_layout()
# plt.savefig('covid_velocity_comparison.png', dpi=300)
plt.show()