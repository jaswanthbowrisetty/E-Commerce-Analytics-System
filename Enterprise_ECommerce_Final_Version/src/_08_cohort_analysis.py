import pandas as pd
import matplotlib.pyplot as plt 
import seaborn as sns

class CohortAnalyzer:
    def __init__(self,df):
        self.df = df.copy()

    # 1. Extracting the purchase month from the invoice
    def create_purchase_month(self):
        self.df['Purchase_Month'] = self.df['InvoiceDate'].dt.to_period('M')
        return self.df

    # 2. creating a cohort month for every customer : earlist purchase month is called as cohort month
    def create_cohort_month(self):
        self.df['Cohort_Month'] = self.df.groupby('CustomerID')['Purchase_Month'].transform('min')    
        return self.df

    # 3. calculating cohort index
    def create_cohort_index(self):
        # (i) calculating purchase year and month
        purchase_month = self.df['Purchase_Month'].dt.month
        purchase_year = self.df['Purchase_Month'].dt.year

        # (ii) calculating cohort year and month
        cohort_month = self.df['Cohort_Month'].dt.month
        cohort_year = self.df['Cohort_Month'].dt.year

        self.df['Cohort_Index'] = (purchase_year-cohort_year)*12 + (purchase_month-cohort_month)

        return self.df

    # 4. cohort table (exclude the final, possibly incomplete month)
    def create_cohort_table(self):
        first_month = self.df['InvoiceDate'].min().to_period('M')
        if self.df['InvoiceDate'].min().day != 1:
            first_month += 1
        last_month = self.df['InvoiceDate'].max().to_period('M') - 1
        counts = self.df.groupby(['Cohort_Month','Purchase_Month'])['CustomerID'].nunique()
        sizes = self.df.groupby('Cohort_Month')['CustomerID'].nunique()
        rows = []
        for month in sizes.index:
            if month < first_month or month > last_month:
                continue
            for period in pd.period_range(month,last_month,freq='M'):
                index = (period.year-month.year)*12 + period.month-month.month
                returning = counts.get((month,period),0)
                rows.append([str(month),str(period),index,sizes[month],returning])
        cohort = pd.DataFrame(rows, columns=['CohortMonth','PurchaseMonth','MonthIndex','CohortSize','ReturningCustomers'])
        cohort['RetentionRate'] = cohort['ReturningCustomers'] / cohort['CohortSize']
        return cohort

    def create_cohort_matrix(self):
        cohort = self.create_cohort_table()
        return cohort.pivot(index='CohortMonth',columns='MonthIndex',values='ReturningCustomers')

    # 5. retention matrix
    def create_retention_matrix(self,cohort_matrix):
        if cohort_matrix.empty:
            return cohort_matrix
        return cohort_matrix.divide(cohort_matrix.iloc[:,0],axis=0)*100

    # 5. Visualization
    def plot_retention(self,retention_matrix):
        if retention_matrix.empty:
            print("Not enough complete months for cohort analysis")
            return
        plt.figure(figsize=(12,7))
        sns.heatmap(
            retention_matrix,
            annot=True, fmt=".1f", vmin=0, vmax=100
        )
        plt.title("Retention Map (in %)")
        plt.xlabel("Cohort Index")
        plt.ylabel("Cohort Month")
        plt.show()
        plt.close()
