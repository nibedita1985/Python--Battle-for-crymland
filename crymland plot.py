# Name- Nibedita Bal, 08/27/2020
#"I have not given or received any unauthorized assistance on this assignment"
# youtube link https://youtu.be/0Vyh08g5zAA
import matplotlib.pyplot as plt
import datetime
import numpy as np
import pandas as pd
series = pd.read_csv (r'D:\Summer 2020\DSC 430 Python Programming\Module 10\Assignments\simulation.csv',usecols=['Week', 'Total Actors Not Jailed'])
#print (df)
series.set_index('Week',inplace=True,drop=True)
series.plot()
plt.show()
#----------total jailed 
series = pd.read_csv (r'D:\Summer 2020\DSC 430 Python Programming\Module 10\Assignments\simulation.csv',usecols=['Week', ' Total Actors Jailed'])
#print (df)
series.set_index('Week',inplace=True,drop=True)
series.plot()
plt.show()

# wealth----------------------------------
series = pd.read_csv (r'D:\Summer 2020\DSC 430 Python Programming\Module 10\Assignments\simulation.csv',usecols=['Week', ' Wealth'])
#print (df)
series.set_index('Week',inplace=True,drop=True)
series.plot()
plt.show()
#bribe--------------------------------
series = pd.read_csv (r'D:\Summer 2020\DSC 430 Python Programming\Module 10\Assignments\simulation.csv',usecols=['Week', ' Total Bribe'])
#print (df)
series.set_index('Week',inplace=True,drop=True)
series.plot()
plt.show()