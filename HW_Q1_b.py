# 資料範圍 : 2025/01~2025/03 出站
# 圖表內容 : 大安、公館站的一、二、三月份出站人數比較
# 圖表類型 : xy散佈圖
# ===============================================

# 引用函式庫
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# 讀取捷運人流資料集
df_Jan = pd.read_csv("202501_out.csv", thousands=",")
df_Feb = pd.read_csv("202502_out.csv", thousands=",")
df_Mar = pd.read_csv("202503_out.csv", thousands=",")

# 取出所需的內容 (時間、所需站別的人數)
date_Jan = list(df_Jan.iloc[:,0])
date_Feb = list(df_Feb.iloc[:,0])
date_Mar = list(df_Mar.iloc[:,0])
df_Jan = df_Jan.dropna(subset=["大安"])
df_Jan = df_Jan.dropna(subset=["公館"])
df_Feb = df_Feb.dropna(subset=["大安"])
df_Feb = df_Feb.dropna(subset=["公館"])
df_Mar = df_Mar.dropna(subset=["大安"])
df_Mar = df_Mar.dropna(subset=["公館"])

# 彙整各個月份的資料
list_DA_all = list(df_Jan["大安"]) + list(df_Feb["大安"]) + list(df_Mar["大安"])
list_GG_all = list(df_Jan["公館"]) + list(df_Feb["公館"]) + list(df_Mar["公館"])

# 繪製圖表
plt.scatter(list_DA_all, list_GG_all)
plt.xlabel("Ridership of Daan")          # x軸標題
plt.ylabel("Ridership of Gongguan")      # y軸標題
plt.title("The  ridership count of Daan and Gongguan MRT station in 2025 Jan.~Mar.")     # 圖表標題
plt.show()