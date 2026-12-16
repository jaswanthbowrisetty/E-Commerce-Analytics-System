class DataInspector:
    def __init__(self,df):
        self.df = df
        print("\n\nData Inspection Phase\n\n")

    def preview_data(self):
        print("\nTop 5 rows : ")
        print(self.df.head())
        print("\nBottom 5 rows ")
        print(self.df.tail())

    def dataset_shape(self):
        rows,cols = self.df.shape
        print("rows : ",rows, "\ncols : ", cols)

    def summary(self):
        print("Summary :")
        self.df.info()
        print(self.df.columns)
        print(self.df.describe())

    def inspect_data(self):
        self.preview_data()
        self.dataset_shape()
        self.summary()
