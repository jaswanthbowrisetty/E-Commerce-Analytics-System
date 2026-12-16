class DataQuality:
    def __init__(self,df):
        self.df = df

    def check_missing_values(self):
        print("Checking Missing Values ")
        missing_values = self.df.isnull().sum()
        print(missing_values)

    def check_duplicates(self):
        print("\nChecking duplicates ")
        duplicates = self.df.duplicated().sum()
        print("Total duplicate rows in the dataset : ",duplicates)

    def unique_entites(self):
        print("Dealing with Unique entites")
        print("Unique countries ",self.df['Country'].unique())
        print("No of Unique countries : ",self.df["Country"].nunique())
        print("No of Unique customers : ",self.df["CustomerID"].nunique())

    def check_negative_quantites(self):
        print("Negative Quantity Records")
        neg_qty = self.df[self.df['Quantity']<0]
        print(neg_qty.head())
        print(len(neg_qty))

    def check_negative_unitprices(self):
         print("Negative Unit Prices")
         neg_unit_prices = self.df[self.df['UnitPrice']<0]
         print(neg_unit_prices.head())
         print(len(neg_unit_prices))
    
    
    def check_quality(self):
        self.check_missing_values()
        self.check_duplicates()
        self.unique_entites()
        self.check_negative_quantites()
        self.check_negative_unitprices()
