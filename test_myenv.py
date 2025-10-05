import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import statistics as sta

arr_1d = np.array([1,2,3,4,5])
#print(arr_1d)
arr_random = np.random.rand(3,4)
#print(arr_random)

df_out1 = pd.read_csv("202501_out.csv")
#print(df_out1.head())
#print(df_out1["大安"])

df_date = df_out1.iloc[:,0]
num_list = [int(s.replace(',','')) for s in df_out1["大安"]]
data = {'Date': df_date, 'Number': num_list}
table = pd.DataFrame(data)
#print(table)

#print("\nSort:")
#print(table.sort_values(by="Number", ascending=False))

print("\nMean:")
print(sta.mean(num_list))

# ==========================================
#plt.bar(df_date, df_out1["大安"])
plt.boxplot(num_list)
plt.title("大安站")
plt.show()


