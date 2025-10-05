# 資料範圍 : 2025/01 出站
# 圖表內容 : 大安、北車、公館、中山站的一月份出站人數
# 圖表類型 : 摺線圖
# ===============================================

# 函式庫
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdate

# 讀取捷運人流資料集，取出所需的內容，合併成table
df_Jan = pd.read_csv("202501_out.csv")
date_Jan = list(df_Jan.iloc[:,0])
list_DA = [int(s.replace(',','')) for s in df_Jan["大安"]] 
list_GG = [int(s.replace(',','')) for s in df_Jan["公館"]]
list_ZS = [int(s.replace(',','')) for s in df_Jan["中山"]]
list_TM = [int(s.replace(',','')) for s in df_Jan["台北車站"]]
table = {'Date': date_Jan, 'Daan': list_DA, 'Gongguan': list_GG, 'Zhongshan': list_ZS, 'Taipei Main': list_TM}

# 將四個站的人數資訊繪於圖表上(x軸：日期；　圖標：ｏ；　標籤：站名)
plt.plot(date_Jan, list_DA, marker="o", label = "Daan")
plt.plot(date_Jan, list_GG, marker="o", label = "Gongguan")
plt.plot(date_Jan, list_ZS, marker="o", label = "Zhongshan")
plt.plot(date_Jan, list_TM, marker="o", label = "Taipei Main")

# 設定x軸的表示方式為5天為間隔
plt.gca().xaxis.set_major_locator(mdate.DayLocator(interval = 5))
plt.gca().xaxis.set_major_formatter(mdate.DateFormatter('%m/%d'))

# 增加圖表資訊
plt.xlabel("Date")          # x軸標題
plt.ylabel("Ridership")     # y軸標題
plt.legend()                # 顯示圖例
plt.title("The ridership count of Daan, Gongguan, Zhongshan, and Taipei Main MRT station in 2025 Jan.")  # 圖表標題
plt.show()                  # 顯現圖表