import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import numpy as np

class EDA_analyzer:
    def __init__(self,df):
        self.df = df.copy()

    # 1. Revenue analysis
    def total_revenue(self):
        total_revenue = self.df['Revenue'].sum()
        print("\nTotal Revenue : ",total_revenue)

    def revenue_distribution(self):
        plt.figure(figsize=(10,8))
        mydf = self.df[ (self.df['Revenue']<10000) & (self.df['Revenue']>0) ]
        sns.histplot(
            mydf['Revenue'],
            bins = 200,
            kde = True,
            color="steelblue"
        )
        plt.xlim(0,250)
        plt.show()
        plt.close()

    # 2. product analysis
    def top_products_by_revenue(self):

        revenue = (
            self.df.groupby('Description')['Revenue'].sum()
            .sort_values(ascending=False)
        ) 

        print(revenue.head(10))

        top_products = revenue.head(7)
        top_products.plot(kind='bar')
        plt.title("Top products by revenue")   
        plt.xlabel("Product")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.ylabel("Revenue")
        plt.show()
        plt.close()

    def top_products_by_quantity(self):
        quantity = (self.df.groupby('Description')['Quantity'].sum()
                    .sort_values(ascending=False))
    

        print(quantity.head(10))
    
        top_products = quantity.head(10)
        top_products.plot(kind='bar')
        plt.title("Top products by quantity")   
        plt.xlabel("Product")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.ylabel("Quantity")
        plt.show()
        plt.close()

    def top_products_by_frequency(self):
        frequency = self.df.groupby('Description')['InvoiceNo'].nunique().sort_values(ascending=False)

        print(frequency.head(10))

        top_products = frequency.head(10)
        sns.barplot(
            color="steelblue",
            x = top_products.values,
            y = top_products.index
        )
        plt.title("Top products by frequency")   
        plt.xlabel("Frequency")
        plt.tight_layout()
        plt.ylabel("Product")
        plt.show()
        plt.close()

    # 3. customer analysis
    def top_customers_by_revenue(self):
        top_customers = self.df.groupby('CustomerID')['Revenue'].sum().sort_values(ascending=False).head(10)

        print("\nTop Customers by Revenue ")
        sns.barplot(
            color="steelblue",
            x = top_customers.index,
            y = top_customers.values
        )
        plt.title("Top Customers by Revenue")
        plt.tight_layout()
        plt.show()
        plt.close()

    def top_customers_by_frequency(self):
        top_customers = self.df.groupby('CustomerID')['InvoiceNo'].nunique().sort_values(ascending=False).head(10)

        print("\nTop Customers by Frequency ")
        sns.barplot(
            color="steelblue",
            x = top_customers.index,
            y = top_customers.values
        )
        plt.title("Top Customers by Frequency")
        plt.tight_layout()
        plt.show()
        plt.close()

    def customer_vs_revenue_distribution(self):
        customer_revenue = self.df.groupby('CustomerID')['Revenue'].sum()
        sns.histplot(
            customer_revenue,
            kde = True,
            log_scale = True,
            color="steelblue"
        )
        plt.title("Revenue Distribution")
        plt.tight_layout()
        plt.show()
        plt.close()

    # 4. Region Analysis (Country-Wise analysis)
    def revenue_by_country(self):
        country_revenue = (self.df.groupby('Country')['Revenue'].sum()).sort_values(ascending = False).head(10)

        print("\nRevenue by Country")
        sns.barplot(
            color="steelblue",
            x = country_revenue.values,
            y = country_revenue.index
        )
        plt.title("Top 10 Country by Revenue")
        plt.tight_layout()
        plt.show()
        plt.close()

    def unique_customers_by_country(self):
        unique_customers_count = self.df.groupby('Country')['CustomerID'].nunique().sort_values(ascending = False).head(10)
        
        print("\nTop 10 Country by Customer Count ")
        sns.barplot(
            color="steelblue",
            x = unique_customers_count.values,
            y = unique_customers_count.index
        )
        plt.title("Top 10 Country by Customer Count")
        plt.tight_layout()
        plt.show()
        plt.close()
        
    def top_transactions_by_country(self):
        top_transactions = self.df.groupby('Country')['InvoiceNo'].nunique().sort_values(ascending=False).head(10)

        print("\nTop 10 Countries by Transactions")
        sns.barplot(
            color="steelblue",
            x = top_transactions.values,
            y = top_transactions.index
        )
        plt.title("Top 10 Countries by Orders")
        plt.show()
        plt.close()

    # 5. Time intelligence (timely analysis)
    def month_over_month_trend(self):
        monthly = self.df.groupby(self.df['InvoiceDate'].dt.to_period('M'))['Revenue'].sum().sort_index()

        monthly = monthly.reindex(pd.period_range(monthly.index.min(), monthly.index.max(), freq="M"))
        complete = monthly.iloc[:-1].copy()
        if self.df['InvoiceDate'].min().day != 1:
            complete = complete.iloc[1:]
        growth = complete.pct_change(fill_method=None).mul(100)
        print(pd.DataFrame({'Revenue': monthly, 'MoM_pct_complete_months': growth}))
        plt.figure(figsize=(10, 5))
        plt.plot(monthly.index.astype(str), monthly.values, marker='o')
        plt.title('Monthly sales revenue (last month may be partial)')
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()
        plt.close()

    def year_over_year_trend(self):
        monthly = self.df.groupby(self.df['InvoiceDate'].dt.to_period('M'))['Revenue'].sum().sort_index().iloc[:-1]
        if self.df['InvoiceDate'].min().day != 1:
            monthly = monthly.iloc[1:]
        if not monthly.empty:
            monthly = monthly.reindex(pd.period_range(monthly.index.min(), monthly.index.max(), freq="M"))
        yoy = monthly.pct_change(periods=12, fill_method=None).mul(100).dropna()
        if yoy.empty:
            print('YoY unavailable: no comparable fully observed months 12 months apart.')
        else:
            print(yoy.rename('YoY Growth (%)'))

    def weekday_analysis(self):
        weekday_sales = self.df.groupby('DayName')['Revenue'].sum()
        print(weekday_sales)
        myorder = [
            'Monday',
            'Tuesday',
            'Wednesday',
            "Thursday",
            'Friday',
            'Saturday',
            'Sunday'
        ]
        weekday_sales = weekday_sales.reindex(myorder)
        plt.figure(figsize=(12,6))
        sns.barplot(
            color="steelblue",
            x = weekday_sales.index,
            y = weekday_sales.values
        )
        plt.title("Weekday analysis")
        plt.tight_layout()
        plt.show()
        plt.close()

    def hourly_purchase_count(self):
        hourly_count = self.df.groupby('Hour')['InvoiceNo'].nunique()
        sns.lineplot(
            color="steelblue",
                    x = hourly_count.index,
                    y = hourly_count.values,
                    marker = '*'
                )
        plt.title("Hourly Analysis")
        plt.xlabel("Hour")
        plt.ylabel("Orders")
        plt.tight_layout()
        plt.show()
        plt.close()

    # 6. Statistical analysis
    def revenue_analysis(self):
        average_mean = self.df['Revenue'].mean()
        middle_value = self.df['Revenue'].median()
        spread = self.df['Revenue'].std()
        min_revenue = self.df['Revenue'].min()
        max_revenue = self.df['Revenue'].max()
        print(f"Mean : {average_mean:.2f}")
        print(f"Median : {middle_value:.2f}")
        print(f"Standard deviation : {spread:.2f}")
        print(f"Min : {min_revenue:.2f}, Max : {max_revenue:.2f}")

    def quartiles(self):

        q1 = self.df['Revenue'].quantile(0.25)
        q2 = self.df['Revenue'].quantile(0.50)
        q3 = self.df['Revenue'].quantile(0.75)
        iqr = q3 - q1

        print(f"Q1 : {q1:.2f}\nQ2 : {q2:.2f}\nQ3 : {q3:.2f}\nIQR : {iqr:.2f}")

        plt.figure(figsize=(12,8))
        sns.boxplot(
            color="steelblue",
            x = self.df['Revenue']
        )
        plt.xscale('log')
        plt.title("Revenue Boxplot")
        plt.show()
        plt.close()

    # 7. Co-relation Analysis  : works on numeric columns
    def correlation_analysis(self):

        numeric_df = self.df.select_dtypes(include= np.number)
        print(numeric_df.head())

        corelation = numeric_df.corr().round(2)

        sns.heatmap(
            corelation,
            annot = True,
            cmap = 'Reds'
        )
        plt.title("Correlation Heatmap")
        plt.show()
        plt.close()

    def skewness_analysis(self):
        skewness = self.df['Revenue'].skew()
        print(f"Skewness : {skewness:.2f}")
        if skewness > 0:
            print("Right Skwed Distribution")
        elif skewness < 0:
            print("Left Skwed Distribution")
        else:
            print("Symmtric Distribution")
