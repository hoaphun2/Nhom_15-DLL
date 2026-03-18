import matplotlib.pyplot as plt
import seaborn as sns

class DataVisualizer:
    def __init__(self, df):
        self.df = df
        
    def plot_target_distribution(self, target_col):
        plt.figure(figsize=(8, 4))
        sns.countplot(data=self.df, x=target_col, palette='viridis')
        plt.title(f'Phân phối của {target_col}')
        plt.show()

    def plot_correlation_heatmap(self, target_col, top_n=10):
        plt.figure(figsize=(10, 8))
        corr = self.df.corr()
        top_corr = corr[[target_col]].sort_values(by=target_col, ascending=False).head(top_n)
        sns.heatmap(top_corr, annot=True, cmap='coolwarm')
        plt.title(f'Top {top_n} đặc trưng tương quan với {target_col}')
        plt.show()
