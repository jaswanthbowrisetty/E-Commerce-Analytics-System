import config
from src._01_data_loading import DataLoader
from src._02_data_inspection import DataInspector
from src._03_data_quality import DataQuality
from src._04_data_cleaning import DataCleaning
from src._05_feature_engineering import FeatureEngineering
from src._06_eda import EDA_analyzer
from src._07_rfm_analysis import RFM_Analyzer
from src._08_cohort_analysis import CohortAnalyzer
from src._09_final_dashboard import ExecutiveDashboard

def main():
    # 1. Data loading Phase
    loading_permission = DataLoader(config.DATA_PATH, config.ENCODING)
    df = loading_permission.load_data()
    
    # 2. Data Inspection Phase
    inspector = DataInspector(df)
    inspector.inspect_data()

    # 3. Quality Check Phase
    check_quality = DataQuality(df)
    check_quality.check_quality()

    # 4. Cleaning Phase
    data_cleaner = DataCleaning(df)
    cleaned_df = data_cleaner.clean_data()

    # 5. Feature Engineering
    feature_engineer = FeatureEngineering(cleaned_df)
    featured_df = feature_engineer.create_features()

    # 6. EDA (Exploratory data analysis)
    eda_analyzer = EDA_analyzer(featured_df)

    # (i) Revenue analysis
    eda_analyzer.total_revenue()
    eda_analyzer.revenue_distribution()

    # (ii) Product analysis
    eda_analyzer.top_products_by_revenue()
    eda_analyzer.top_products_by_quantity()
    eda_analyzer.top_products_by_frequency()

    # (iii) Customer analysis
    eda_analyzer.top_customers_by_revenue()
    eda_analyzer.top_customers_by_frequency()
    eda_analyzer.customer_vs_revenue_distribution()

    # (iv) Region Analysis
    eda_analyzer.revenue_by_country()
    eda_analyzer.unique_customers_by_country()
    eda_analyzer.top_transactions_by_country()

    # (v) Time Intelligence
    eda_analyzer.month_over_month_trend()
    eda_analyzer.year_over_year_trend()
    eda_analyzer.weekday_analysis()
    eda_analyzer.hourly_purchase_count()

    # (vi) Statistical Analysis
    eda_analyzer.revenue_analysis()
    eda_analyzer.quartiles()
    eda_analyzer.skewness_analysis()

    # (vii) Co-relation Analysis
    eda_analyzer.correlation_analysis()

    # 7. RFM Analysis
    rfm_analyzer = RFM_Analyzer(featured_df)
    rfm_table = rfm_analyzer.calculate_rfm()
    print(rfm_table.head())

    rfm_table = rfm_analyzer.calculate_rfm_scores(rfm_table)
    rfm_table = rfm_analyzer.combine_rfm_scores(rfm_table)
    rfm_table = rfm_analyzer.create_segments(rfm_table)

    print(rfm_table.head())

    # 8. Cohort Analysis
    print("\n\nCohort Analysis\n\n")
    cohort_analyzer = CohortAnalyzer(featured_df)
    cohort_analyzer.create_purchase_month()
    cohort_analyzer.create_cohort_month()
    cohort_analyzer.create_cohort_index()

    cohort_matrix = cohort_analyzer.create_cohort_matrix()
    retention_matrix = cohort_analyzer.create_retention_matrix(cohort_matrix)
    cohort_analyzer.plot_retention(retention_matrix)

    # 9. final dashboard (Summary)
    dashboard = ExecutiveDashboard(featured_df,rfm_table)
    dashboard.generate_dashboard()

if __name__ == "__main__":
    main()
