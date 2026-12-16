import pandas as pd
import os 

class DataLoader:
    def __init__(self,file_path,encoding):
        self.file_path = file_path
        self.encoding = encoding
        print("\n\nData Loading Phase\n\n")

    def validate(self): 
        if not os.path.exists(self.file_path):
            raise FileNotFoundError("File not found")

    def load_data(self):
        self.validate()
        df = pd.read_csv(self.file_path, encoding=self.encoding,
                         dtype={'InvoiceNo': str, 'StockCode': str})
        print("Data Loaded successfully")
        return df
