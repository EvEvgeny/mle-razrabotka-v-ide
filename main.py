from  src.reporter import DataFrameReporter
import pandas as pd

def main():
    data = pd.read_csv('data/payments.csv')
    report = DataFrameReporter()
    report.show_report(data)

if __name__ == '__main__': 
    main()