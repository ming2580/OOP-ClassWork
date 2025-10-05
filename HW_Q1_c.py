# 資料範圍 : 2025/01~2025/03 出站
# 圖表內容 : 台北車站的一、二、三月份出站人數
# 圖表類型 : 盒鬚圖、直方圖
# ===============================================

# 引用函式庫
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# 讀取捷運人流資料集
df_Jan = pd.read_csv("202501_out.csv", thousands = ",")
df_Feb = pd.read_csv("202502_out.csv", thousands = ",")
df_Mar = pd.read_csv("202503_out.csv", thousands = ",")

# 取出所需的內容 (時間、所需站別的人數)，轉換成數字
def data_to_num(df, colname = "台北車站"):
    s = df[colname].astype(str).str.replace(",", "")     # 轉為字串，若為NaN轉為nan，並移除千分位逗號
    s = pd.to_numeric(s, errors="coerce")                # 轉為數字，若無法則設為NaN
    s = s.dropna().reset_index(drop=True)                # 移除所有NaN
    return s                                             # 回傳處理完畢的series

num_Jan = data_to_num(df_Jan, "台北車站")
num_Feb = data_to_num(df_Feb, "台北車站")
num_Mar = data_to_num(df_Mar, "台北車站")

# 繪製盒鬚圖 ========================================================================
# 整合資料並設定項目標籤
data = [num_Jan, num_Feb, num_Mar]
labels = ["Jan.", "Feb.", "Mar."]

# 設定圖表規格
plt.figure(figsize=(8,5))       # 設定圖表尺寸
bp = plt.boxplot(data, labels=labels, showmeans=True, meanprops={
    "marker":"D", "markeredgecolor":"black", "markerfacecolor":"white"
})      # 設定圖表

plt.ylabel("Ridership")         # 圖表y軸標題
plt.title("The ridership count of Taipei Main MRT station in 2025 Jan.~Mar.")   # 圖表標題
plt.grid(axis="y", linestyle="--", alpha=0.4)       # 將圖表加上網隔線(沿y軸方向、虛線、設定透明度)
plt.show()      # 顯示圖表
plt.cla()       # 清除圖表的內容與設定

# 繪製直方圖 ========================================================================
# 串接三個月份的series，並重新計算index(舊的索引移除)
list_TM_all = pd.concat([num_Jan, num_Feb, num_Mar]).reset_index(drop=True)  

# 設定直方圖資訊的分距邊界   
min_b = (list_TM_all.min() // 5000) * 5000          # 計算最小人數為幾個最小單位(5000)
max_b = ((list_TM_all.max() // 5000) +1 ) * 5000    # 計算最大人數為幾個最小單位(5000)
bins = np.arange(min_b, max_b+1, 5000)              # 生成最小單位下的最小值至最大值的等差數列

plt.hist(list_TM_all, bins='auto', edgecolor="black")     # 繪製直方圖(資料範圍、組距、值條的邊框顏色)
plt.title("The ridership count of Taipei Main MRT station in 2025 Jan.~Mar.")   # 設定標題
plt.xlabel("Ridership")         # 圖表x軸標題
plt.ylabel("Frequency")         # 圖表y軸標題
plt.xticks(bins, rotation=45)   # 設定x軸標籤(組距、標籤文字旋轉角度)
plt.show()                      # 顯示圖表