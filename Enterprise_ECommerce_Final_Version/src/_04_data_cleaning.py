import pandas as pd

class DataCleaning:
    def __init__(self,df):
        print("\nData Cleaning Phase\n")
        self.df = df.copy()

    # 1. removing the duplicate rows
    def remove_duplicates(self):
        self.df = self.df.drop_duplicates()

    # 2. removing missing customer_ids
    def remove_missing_customer_IDs(self):
        self.df = self.df.dropna(subset = ['CustomerID'])

    # 3. removing the negative quantity entities
    def remove_negative_quantities(self):
        self.df = self.df[self.df['Quantity']>0]

    # 4. removing the negative unit prices
    def remove_negative_unit_prices(self):
        self.df = self.df[self.df['UnitPrice']>0]

    # 5. convert invoice date to datetime
    def convert_invoice_date(self):
        self.df['InvoiceDate'] = pd.to_datetime(self.df['InvoiceDate'], errors='coerce')
        self.df = self.df.dropna(subset=['InvoiceDate'])

    # 6. stadardization
    def standardize_description(self):
        self.df['Description'] = self.df['Description'].fillna('(UNKNOWN)').str.strip().str.upper()
        self.df['Country'] = self.df['Country'].fillna('(UNKNOWN)')

    # 7. converting customer_ID
    def change_customerID_type(self):
        self.df['CustomerID'] = (self.df['CustomerID'].astype(int)).astype(str)

    def clean_data(self):
        self.remove_duplicates()
        self.remove_missing_customer_IDs()
        self.remove_negative_quantities()
        self.remove_negative_unit_prices()
        self.convert_invoice_date()
        self.standardize_description()
        self.change_customerID_type()

        if self.df.empty:
            raise ValueError("No valid transactions after cleaning")
        return self.df
