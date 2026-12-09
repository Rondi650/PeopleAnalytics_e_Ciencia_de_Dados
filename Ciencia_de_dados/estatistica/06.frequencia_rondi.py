import pandas as pd

d = pd.DataFrame([92, 81, 100, 92, 71, 73, 100, 92, 84, 100, 73, 92, 73, 84, 92, 92, 92, 84, 73, 100], columns=['Notas'])

d2 = d.value_counts().to_frame()

d2 = d2.rename(columns={'count':'Frequência Simples'}).reset_index().sort_values(by='Frequência Simples')

d2['Frequência Relativa'] = d2['Frequência Simples'] / d2['Frequência Simples'].sum()

d2['Frequência Acumulada'] = d2['Frequência Simples'].cumsum()

d2['Frequência Relativa Acumulada'] = d2['Frequência Acumulada'] / d2['Frequência Simples'].sum()

