class ExecutiveDashboard:

    def __init__(self,df,rfm_table):
        self.df = df
        self.rfm_table = rfm_table

    # 1. Total revenue
    def total_revenue(self):
        return self.df['Revenue'].sum()

    # 2. Total Customers
    def total_customers(self):
        return self.df['CustomerID'].nunique()

    # 3. Total orders
    def total_orders(self):
        return self.df['InvoiceNo'].nunique()
    
    # 4. Average order value (AOV)
    def average_order_value(self):
        revenue = (
            self.total_revenue()
        )

        orders = (
            self.total_orders()
        )

        return revenue / orders
    
    # 5. Top Country
    def top_country(self):
        return (
            self.df.groupby(
                'Country'
            )['Revenue']
            .sum()
            .idxmax()
        )

    # 6. Top Product
    def top_product(self):
        return (
            self.df.groupby(
                'Description'
            )['Revenue']
            .sum()
            .idxmax()
        )
    
    # 7. VIP customers
    def vip_customers(self):
        return (
            self.rfm_table[
                self.rfm_table[
                    'Segment'
                ] == 'VIP Customer'
            ]
            .shape[0]
        )

    def generate_dashboard(self):
        print("\n" + "=" * 50)
        print("EXECUTIVE DASHBOARD")
        print("=" * 50)
        print(f"Total Revenue: {self.total_revenue():,.2f}")
        print(f"Total Customers: {self.total_customers()}")
        print(f"Total Orders: {self.total_orders()}")
        print(f"Average Order Value: {self.average_order_value():.2f}")
        print(f"Top Country: {self.top_country()}")
        print(f"Top Product: {self.top_product()}")
        print(f"VIP Customers: {self.vip_customers()}")
        print("=" * 50)
