class FeatureEngineering:
    def __init__(self,df):
        print("\nFeature Engineering")
        self.df = df.copy()

    def create_revenue(self):
        self.df['Revenue'] = self.df['Quantity'] * self.df['UnitPrice']

    def extract_year(self):
        self.df['Year'] = self.df['InvoiceDate'].dt.year

    def extract_month(self):
        self.df['Month'] = self.df['InvoiceDate'].dt.month

    def extract_day(self):
        self.df['Day'] = self.df['InvoiceDate'].dt.day

    def extract_hour(self):
        self.df['Hour'] = self.df['InvoiceDate'].dt.hour

    def extract_month_name(self):
        self.df['Month_name'] = self.df['InvoiceDate'].dt.month_name()

    def extract_day_name(self):
        self.df['DayName'] = self.df['InvoiceDate'].dt.day_name()
    

    def create_features(self):
        self.create_revenue()
        self.extract_year()
        self.extract_month()
        self.extract_day()
        self.extract_hour()
        self.extract_month_name()
        self.extract_day_name()

        return self.df
