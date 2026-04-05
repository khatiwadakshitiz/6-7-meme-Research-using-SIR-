import pandas as pd
import matplotlib.pyplot as plt
import matplotlib as mpl
# making cleaner graphs
mpl.rcParams['axes.spines.right'] = False
mpl.rcParams['axes.spines.top'] = False

#targeting my csv file 
df = pd.read_csv('overall_covid.csv')
df['date'] = pd.to_datetime(df['date'], unit = 'D', origin = '1899-12-30')
# print(df['date'].head(10))
plt.figure(figsize = (10,6))

# defining x an y 
plt.plot(df['date'],df['normalized S'], color = '#008000', linewidth = 2, label= 'Susceptible(S)')
plt.plot(df['date'],df['normalized_I'], color = '#FF0000', linewidth = 2, label= 'Infectious(I)')
plt.plot(df['date'],df['normalized_R'], color = '#FFDE57', linewidth = 2, label= 'Removal(R)')

#add label, title and legends: 
plt.xlabel('Date(2020-2022)', fontsize = 12 , fontweight = 'bold')
plt.ylabel('Normalized SIR' ,fontsize = 12 , fontweight = 'bold')
plt.title('SIR graph of overall_covid period', fontsize= 12, pad= 20 )
plt.grid(False)
plt.legend(frameon = False, loc = 'upper left', bbox_to_anchor = (0.02,0.95))

# handling x units 
plt.xticks(rotation = 45, ha = 'right')
plt.tight_layout()
# plt.savefig('graphs_python/overall_covid_graph.png')
plt.show()

