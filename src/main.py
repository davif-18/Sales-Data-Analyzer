from data_loader import ReceiveData, PATH
from analyzer import DataStructure, Order_Date_Analysis

df = ReceiveData.read_csv(PATH)
structure = DataStructure.inspect_data(df.copy())

years = Order_Date_Analysis.extract_order_years(df)
months = Order_Date_Analysis.extract_order_months(df)
quantities_years = Order_Date_Analysis.sum_defaultdict(years)
quantities_months = Order_Date_Analysis.sum_defaultdict(months)

print(quantities_years)
print(quantities_months)