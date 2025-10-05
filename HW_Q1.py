import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdate
import statistics as sta
from datetime import datetime, timedelta

# ===================================================================
# 挑選某一個月的進 ( 或出 ) 站資料，畫出該資料四個站的時間序列 ( 疊在同一張圖上 )
# 都用出站數
df_Jan = pd.read_csv("202501_out.csv")
date_Jan = list(df_Jan.iloc[:,0])
list_DA = [int(s.replace(',','')) for s in df_Jan["大安"]] 
list_GG = [int(s.replace(',','')) for s in df_Jan["公館"]]
list_ZS = [int(s.replace(',','')) for s in df_Jan["中山"]]
list_TM = [int(s.replace(',','')) for s in df_Jan["台北車站"]]

table = {'Date': date_Jan, 'Daan': list_DA, 'Gongguan': list_GG, 'Zhongshan': list_ZS, 'Taipei Main': list_TM}
plt.plot(date_Jan, list_DA, marker="o", label = "Daan")
plt.plot(date_Jan, list_GG, marker="o", label = "Gongguan")
plt.plot(date_Jan, list_ZS, marker="o", label = "Zhongshan")
plt.plot(date_Jan, list_TM, marker="o", label = "Taipei Main")

plt.gca().xaxis.set_major_locator(mdate.DayLocator(interval = 5))
plt.gca().xaxis.set_major_formatter(mdate.DateFormatter('%m/%d'))
plt.xlabel("Date")
plt.ylabel("Ridership")
plt.legend()
#plt.xticks(rotation = 45)
plt.tight_layout()
plt.title("The ridership count of Daan, Gongguan, Zhongshan, and Taipei Main MRT station in 2025 Jan.")
plt.show()
plt.cla()
# ===================================================================
# (c) 請挑選其中一個站連續 3 個月的資料，接著繪出這個站這 3 個月的盒鬚圖與直方圖


df_Feb = pd.read_csv("202502_out.csv", thousands=",")
df_Feb = df_Feb.dropna(subset=["台北車站"])
df_Feb = df_Feb.dropna(subset=["大安"])
df_Feb = df_Feb.dropna(subset=["公館"])
df_Mar = pd.read_csv("202503_out.csv", thousands=",")
df_Mar = df_Mar.dropna(subset=["台北車站"])
df_Mar = df_Mar.dropna(subset=["大安"])
df_Mar = df_Mar.dropna(subset=["公館"])
date_Feb = list(df_Feb.iloc[:,0])
date_Mar = list(df_Mar.iloc[:,0])
date_list = date_Jan + date_Feb + date_Mar

list_TM_all = list_TM + list(df_Feb["台北車站"]) + list(df_Mar["台北車站"])


#plt.boxplot(list_TM_all)

#plt.boxplot()
#plt.boxplot(list_TM)
#plt.boxplot(list(df_Feb["台北車站"]))
#plt.boxplot(list(df_Mar["台北車站"]))
plt.title("The ridership count of Taipei Main MRT station in 2025 Jan.~Mar.")
#plt.show()
plt.cla()


list_TM_all = [int(i/5000)*5000 for i in list_TM_all]
#list_TM_all = [int(i*5000) for i in list_TM_all]
#list_TM_all = [(int(i)/5000)*5000 for i in list_TM_all]
#print(list_TM_all)
plt.hist(list_TM_all, bins='auto', edgecolor="black")
plt.title("The ridership count of Taipei Main MRT station in 2025 Jan.~Mar.")
#plt.show()
plt.cla()

# ===================================================================
# (b) 請挑選兩個站的 3 個月資料，接著繪出這兩個站的 xy 散佈圖，其中 x 軸是第一個站的人流量、 y 軸是第二站的人流量
list_DA_all = list_DA + list(df_Feb["大安"]) + list(df_Mar["大安"])
list_GG_all = list_GG + list(df_Feb["公館"]) + list(df_Mar["公館"])

plt.scatter(list_DA_all, list_GG_all)
plt.xlabel("Daan")
plt.ylabel("Gongguan")
plt.title("The  ridership count of Daan and Gongguan MRT station in 2025 Jan.~Mar.")
#plt.show()

#print(date_list)
#print(list_DA_all)