import pandas as pd
import matplotlib.pyplot as plt
import matplotlib as mpl

#clean the charts 
mpl.rcParams['axes.spines.right'] = False
mpl.rcParams['axes.spines.top'] = False

#Target a file
df = pd.read_csv('prevaccine_covid.csv')
df['date'] = pd.to_datetime(df['date'], unit = 'D', origin = '1899-12-30')
# print(df['date'].head(1))
# print(df['date'].tail(2))

# print(df.head(10))
# Create a figure size
plt.figure(figsize= (10,6))

# Define x and y 
plt.plot(df['date'],df['normalized_S'], color = '#008000', linewidth = 2, label= 'Susceptible(S)')
plt.plot(df['date'],df['normalized_I'], color = '#FF0000', linewidth = 2, label= 'Infectious(I)')
plt.plot(df['date'],df['normalized_R'], color = '#FFDE57', linewidth = 2, label= 'Removal(R)')

# Add label to the graph
plt.xlabel('Date(2020-01-18) - (2020-12-14)', fontsize = 12, fontweight= 'bold')
plt.ylabel('Normalized SIR', fontsize = 12, fontweight= 'bold')
plt.title('SIR graph for preVaccine_covid Period', fontsize = 12 , pad = 20 )

# formating
plt.grid(False)

# Legends
plt.legend(frameon = False, loc = 'upper left', bbox_to_anchor = (0.02, 0.95))

# managing x values 
plt.xticks(rotation = 45)
plt.tight_layout
plt.savefig('graphs_python/prevaccine_covid_graph.png')
plt.show()