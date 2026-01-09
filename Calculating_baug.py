from scipy.interpolate import griddata
import numpy as np
import warnings
import pandas as pd

warnings.filterwarnings("ignore")

path = r'BAGUETTE RANGE SIZE WITH WT.xlsx'
df = pd.read_excel(path)
df_n=df[df['SIZE'].notnull()]
all_values = {} 
for i in range(0,len(df_n.columns)-1,2):
    l1 = list(df_n.iloc[:,i])
    l2 = list(df_n.iloc[:,i+1])
    d1 = {l1[i]:l2[i] for i in range(len(l1))}
    all_values.update(d1)
df1=pd.DataFrame({'Size':all_values.keys(),'Carats':all_values.values()})
df2 = df1[df1['Size'].notnull()]
df2[['Length', 'Width']] = df2['Size'].str.split('x', expand=True).astype(float)

def finding_carat(length, width):
    
    points = df2[['Length', 'Width']].values
    values = df2['Carats'].values

    
    interpolated_value = griddata(points, values, (length, width), method='linear')

    if np.isnan(interpolated_value):
        return f"None"
    else:
        return f"{interpolated_value:.4f}"


# finding_carat(1.62, 0.81)
