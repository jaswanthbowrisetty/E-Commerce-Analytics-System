import os
import sqlite3
import pandas as pd
import config
from src._01_data_loading import DataLoader
from src._04_data_cleaning import DataCleaning
from src._05_feature_engineering import FeatureEngineering
from src._07_rfm_analysis import RFM_Analyzer
from src._08_cohort_analysis import CohortAnalyzer

class BIExport:
    def __init__(self,df,output,threshold):
        self.df = df.copy()
        self.output = output
        self.threshold = threshold
        os.makedirs(output,exist_ok=True)

    # 1. Sales table
    def create_sales(self):
        self.df['Date'] = self.df['InvoiceDate'].dt.strftime('%Y-%m-%d')
        columns = ['InvoiceNo','StockCode','Description','Quantity','UnitPrice',
                   'CustomerID','Country','Date','Hour','Revenue']
        return self.df[columns].copy()

    # 2. Customer table
    def create_customers(self):
        analyzer = RFM_Analyzer(self.df)
        rfm = analyzer.calculate_rfm()
        rfm = analyzer.calculate_rfm_scores(rfm)
        rfm = analyzer.combine_rfm_scores(rfm)
        rfm = analyzer.create_segments(rfm)
        customers = rfm.reset_index()
        customers = customers.rename(columns={'R-Score':'RScore','F-Score':'FScore',
                                               'M-Score':'MScore','RFM Score':'RFMScore'})
        dates = self.df.groupby('CustomerID')['InvoiceDate'].agg(['min','max'])
        dates = dates.rename(columns={'min':'FirstPurchase','max':'LastPurchase'})
        customers = customers.merge(dates,on='CustomerID')
        customers['InactivityStatus'] = 'Active'
        customers.loc[customers['Recency'] >= self.threshold,'InactivityStatus'] = 'Inactive'
        customers['PurchaseStatus'] = 'One-time'
        customers.loc[customers['Frequency'] >= 2,'PurchaseStatus'] = 'Repeat'
        snapshot = self.df['InvoiceDate'].max() + pd.Timedelta(days=1)
        customers['SnapshotDate'] = snapshot.strftime('%Y-%m-%d')
        customers['InactivityThresholdDays'] = self.threshold
        customers['DaysSinceLastPurchase'] = customers['Recency']
        customers['FirstPurchase'] = customers['FirstPurchase'].dt.strftime('%Y-%m-%d')
        customers['LastPurchase'] = customers['LastPurchase'].dt.strftime('%Y-%m-%d')
        return customers

    # 3. Calendar table
    def create_calendar(self):
        start = self.df['InvoiceDate'].min().normalize()
        end = self.df['InvoiceDate'].max().normalize()
        calendar = pd.DataFrame({'Date':pd.date_range(start,end)})
        calendar['Year'] = calendar['Date'].dt.year
        calendar['MonthNumber'] = calendar['Date'].dt.month
        calendar['Month'] = calendar['Date'].dt.strftime('%Y-%m')
        calendar['Weekday'] = calendar['Date'].dt.day_name()
        calendar['Date'] = calendar['Date'].dt.strftime('%Y-%m-%d')
        return calendar

    # 4. Cohort table
    def create_cohorts(self):
        analyzer = CohortAnalyzer(self.df)
        analyzer.create_purchase_month()
        analyzer.create_cohort_month()
        return analyzer.create_cohort_table()

    # 5. Export CSV files and SQL database
    def export_data(self):
        sales = self.create_sales()
        customers = self.create_customers()
        calendar = self.create_calendar()
        cohorts = self.create_cohorts()
        tables = {'Sales':sales,'Customers':customers,'Calendar':calendar,'Cohorts':cohorts}
        with sqlite3.connect(os.path.join(self.output,'analytics.sqlite')) as db:
            for name in tables:
                tables[name].to_csv(os.path.join(self.output,name+'.csv'),index=False)
                tables[name].to_sql(name,db,index=False,if_exists='replace')
            result = db.execute('SELECT SUM(Revenue), COUNT(DISTINCT CustomerID), COUNT(DISTINCT InvoiceNo) FROM Sales').fetchone()
        assert abs(result[0]-sales['Revenue'].sum()) < 0.01
        assert result[1] == len(customers)
        assert result[2] == sales['InvoiceNo'].nunique()
        assert customers['CustomerID'].is_unique
        assert abs(sales['Revenue'].sum()-customers['Monetary'].sum()) < 0.01
        assert cohorts['RetentionRate'].between(0,1).all()
        print('Power BI data exported to',self.output)

if __name__ == '__main__':
    loader = DataLoader(config.DATA_PATH,config.ENCODING)
    df = loader.load_data()
    df = DataCleaning(df).clean_data()
    df = FeatureEngineering(df).create_features()
    exporter = BIExport(df,'powerbi/data',config.INACTIVITY_DAYS)
    exporter.export_data()
