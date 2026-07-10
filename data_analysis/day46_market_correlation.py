import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# دیتای خام آماده برای پروژه امروز شما
raw_market_data = {
    'Drop_Rate': [0.1, 0.5, 0.02, 0.8, 0.05, 0.3, 0.15, 0.01, 0.6, 0.2],
    'Market_Price': [50, 12, 250, 5, 120, 30, 45, 500, 8, 22],
    'Trade_Volume': [1200, 5000, 150, 8000, 600, 2200, 1800, 80, 7000, 3100],
    'Patch_Impact': [2, 1, 5, 1, 4, 2, 3, 5, 1, 2],
    'Inflation_Index': [1.0, 1.02, 1.05, 1.08, 1.1, 1.12, 1.15, 1.18, 1.2, 1.25]
}

# ساخت دیتافریم اصلی
df = pd.DataFrame(raw_market_data)

# ----------------------------------------------------
# 📌 ماموریت دیتاساینس شما از اینجا شروع می‌شود:
# ۱. ماتریس همبستگی را از df استخراج کنید.
# ۲. نمودار Heatmap را با پارامترهای (annot و cmap و linewidths) تنظیم و رسم کنید.
# ----------------------------------------------------
correlation_matrix = df.corr()
sns.heatmap(data=correlation_matrix, annot=True, cmap="coolwarm", linewidths=0.5)
plt.show()