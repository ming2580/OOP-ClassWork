import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdate
import numpy as np
from datetime import datetime, timedelta


#參數
window_size = 6 #移動平均法每一輪的資料量
start_date = "2024-07-01 00:00:00"
end_date = "2024-09-30 23:59:59"


#載入七、八、九月報表
file_Aug = pd.read_excel("202408_cht.ods", sheet_name = "出站資料", engine = "odf", usecols = ["圓山"])
file_Jly = pd.read_excel("202407_cht.ods", sheet_name = "出站資料", engine = "odf", usecols = ["圓山"])
file_Sep = pd.read_excel("202409_cht.ods", sheet_name = "出站資料", engine = "odf", usecols = ["圓山"])

#合併三個報表
file = pd.concat([file_Jly, file_Aug, file_Sep])
row_num = len(file)                                 #得出合併後的報表有多少rows


#更正index，讓index對應到從7/1開始算的第幾日(7/1是第0日，7/2是第1日，以此類推，9/30是第91日)
file.index = list(range(0, row_num))


#移動平均法
def movingAverage(window_size, row_num, file):       #sample_size:多少天之間的移動平均法
    average = []

    for upperbound in range(window_size, row_num + 1):  #每輪向右移動一格資料
        average.append(int(file[upperbound - window_size : upperbound].sum().iloc[0]) / window_size)  #計算平均

    return average

average_y = movingAverage(window_size, row_num, file)


#算出偏移後的日期
average_x_start = datetime.strptime(start_date, "%Y-%m-%d %H:%M:%S")
average_x_end = datetime.strptime(end_date, "%Y-%m-%d %H:%M:%S")

offset = timedelta(window_size/2 + 0.5) #日期偏移值

average_x_start += offset - timedelta(days = 1)
average_x_end -= offset - timedelta(seconds = 1)

average_x = pd.date_range(start = average_x_start, end = average_x_end)


#原始資料
origin_y = []
for i in range(0, 92):
    origin_y.append(int(file.at[i, "圓山"]))

origin_x = pd.date_range(start = start_date, end = end_date)


#輸出
plt.rc('font', family='Microsoft JhengHei')
plt.gca().xaxis.set_major_formatter(mdate.DateFormatter('%m/%d'))   #設定日期格式(由copilot生成)
plt.plot(average_x, average_y, color = 'g', marker = 'o')           #平均後的線
plt.plot(origin_x, origin_y, color = 'r', marker = 'D')             #原始的線
plt.grid(True)
plt.title("圓山捷運站出站人數")
plt.show()