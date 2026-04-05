import pandas as pd 
import matplotlib.pyplot as plt
import matplotlib as mpl

# Clean the graph. 
mpl.rcParams['axes.spines.right']= False
mpl.rcParams['axes.spines.top']= False

# target the file 
df = pd.read_csv('postvaccine_covid.csv')

df['date'] = pd.to_datetime(df['date'], unit = 'D', origin='1899-12-30')
# print(df.head(5))

# figure size
plt.figure(figsize = (10,6))

# plot by define x and y 
plt.plot(df['date'], df['normalized_S'], color = '#008000', linewidth = 2, label = 'Susceptible (S)')
plt.plot(df['date'], df['normalized_I'], color = '#FF0000', linewidth = 2, label = 'Infectious(I)')
plt.plot(df['date'], df['normalized_R'], color = '#FFDE57', linewidth = 2, label = 'Removal(R)')

# print(df['date'].tail(3))

# label 
plt.xlabel('Date (2020-12-15) - (2022-09-14)', fontsize = 12, fontweight = 'bold')
plt.ylabel('Normalized SIR', fontsize = 12, fontweight = 'bold')
plt.title('SIR graph for postVaccine_covid Period', fontsize = 12, pad = 20)

# legends
plt.legend(frameon = False, loc = 'upper left', bbox_to_anchor = (0.2, 1))

# Handling x data because its date
plt.xticks(rotation = 45 )
plt.tight_layout()
# plt.savefig('graphs_python/postvaccine_covid_graph.png')
plt.show()
