import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

raw_market_data = {
    'Item_Name': ['Dragonclaw', 'Arcana', 'Immortal_Chest', 'Courier', 'Ward', 'Sentry', 'Dust', 'Smoke', 'Gem', 'Aghanim'],
    'Drop_Rate': [0.001, 0.05, 0.1, 0.25, 0.5, 0.5, 0.6, 0.6, 0.05, 0.01],
    'Market_Price': [1500, 35, 10, 5, 1, 1, 0.5, 0.5, 25, 120],
    'Trade_Volume': [50, 12000, 45000, 8000, 150000, 160000, 200000, 190000, 3000, 500]
}
class MarketDashboard:
    def __init__(self):
        self.df = pd.DataFrame(raw_market_data)
    def export_volume_chart(self,):
        plt.bar(self.df['Item_Name'],self.df['Trade_Volume'])
        plt.title('volume chart')
        plt.xlabel('Item Name')
        plt.ylabel('Trade Volume')
        plt.xticks(rotation=45)  # این را اضافه کردم تا اسم آیتم‌ها روی هم نیفتند


        plt.savefig('exports/export_volume_chart.png')
        plt.clf()
    def export_price_distribution(self):
        plt.hist(self.df['Market_Price'],bins=5)
        plt.title('price_distribution')
        plt.xlabel('Market Price')
        plt.ylabel('Distribution of Market Price')
        plt.savefig('exports/export_price_distribution.png')
        plt.clf()
    def export_scatter_drop_price(self ):
        plt.scatter(self.df['Market_Price'],self.df['Drop_Rate'])
        plt.title('scatter drop_price')
        plt.xlabel('Market Price')
        plt.ylabel('Drop Rate')
        plt.savefig('exports/export_scatter_drop_price.png')
        plt.clf()
    def run_all(self):
        print("Generating charts...")
        self.export_volume_chart()
        self.export_price_distribution()
        self.export_scatter_drop_price()
        print("Done! Check the 'exports' folder.")
dashboard = MarketDashboard()
dashboard.run_all()