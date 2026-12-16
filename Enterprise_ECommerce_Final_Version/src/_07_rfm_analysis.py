import pandas as pd

class RFM_Analyzer:
    def __init__(self,df):
        self.df = df.copy()

    def calculate_rfm(self):
        ref_date = self.df['InvoiceDate'].max() + pd.Timedelta(days=1)
        rfm_table = self.df.groupby('CustomerID').agg({
            'InvoiceDate': 'max',
            'InvoiceNo': 'nunique',
            'Revenue': 'sum'
        })
        rfm_table.columns = ['Recency', 'Frequency', 'Monetary']
        rfm_table['Recency'] = (ref_date - rfm_table['Recency']).dt.days
        return rfm_table

    def calculate_rfm_scores(self,rfm_table):
        # Equal values receive equal scores.
        r = rfm_table['Recency'].rank(method='average', ascending=False, pct=True)
        f = rfm_table['Frequency'].rank(method='average', pct=True)
        m = rfm_table['Monetary'].rank(method='average', pct=True)

        rfm_table['R-Score'] = pd.cut(r, bins=[0,.2,.4,.6,.8,1], labels=[1,2,3,4,5]).astype(int)
        rfm_table['F-Score'] = pd.cut(f, bins=[0,.2,.4,.6,.8,1], labels=[1,2,3,4,5]).astype(int)
        rfm_table['M-Score'] = pd.cut(m, bins=[0,.2,.4,.6,.8,1], labels=[1,2,3,4,5]).astype(int)
        return rfm_table

    def combine_rfm_scores(self,rfm_table):
        rfm_table['RFM Score'] = (
            rfm_table['R-Score'].astype(str)
            +rfm_table['F-Score'].astype(str)
            +rfm_table['M-Score'].astype(str)
        )

        return rfm_table

    def customer_segmentation(self,each_row):
        r = int(each_row['R-Score'])
        f = int(each_row['F-Score'])
        m = int(each_row['M-Score'])

        if r>=4 and f>=4 and m>=4:
            return "VIP Customer"
        elif f>=4 and m>=3:
            return "Loyal Customer"
        elif r>=4 and m>=3:
            return "Growing Customer"
        elif r<=2 and f<=2 and m<=2:
            return "Lost Customer"
        else:
            return "Regular Customer"

    def create_segments(self, rfm_table):
        rfm_table['Segment']=(
            rfm_table.apply(
                self.customer_segmentation,
                axis = 1
            )
        )
        return rfm_table
