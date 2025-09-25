import pandas as pd

def process_adult_data_currencies():
    df = pd.read_csv("adult.csv",
                     names=['native-country'],
                     usecols=[13],
                     na_values='?',
                     skipinitialspace=True)
    print("Initial shape of the dataset:", df.shape)
    
    exchange_rates = {
        'United-States': 1.0, 'Mexico': 0.05, 'Philippines': 0.017, 'Germany': 1.07,
        'Canada': 0.73, 'El-Salvador': 1.0, 'India': 0.012, 'Cuba': 1.0,
        'England': 1.25, 'Jamaica': 0.0064, 'South-Korea': 0.00073,
        'Dominican-Republic': 0.017, 'Guatemala': 0.13, 'Japan': 0.0064,
        'Italy': 1.07, 'Puerto-Rico': 1.0, 'Columbia': 0.00025, 'Honduras': 0.041,
        'Vietnam': 0.000039, 'Poland': 0.24, 'Haiti': 0.0076, 'Greece': 1.07,
        'Nicaragua': 0.027, 'Portugal': 1.07, 'Ecuador': 1.0, 'Iran': 0.000024,
        'Ireland': 1.07, 'France': 1.07, 'Thailand': 0.027, 'Taiwan': 0.031,
        'China': 0.14, 'Cambodia': 0.00024, 'Laos': 0.00005, 'Yugoslavia': 1.07,
        'Hungary': 0.0028, 'Hong': 0.13, 'Scotland': 1.25, 'Trinadad&Tobago': 0.15,
        'Outlying-US(Guam-USVI-etc)': 1.0
    }
    
    df['simplified_exchange_rate'] = df['native-country'].map(exchange_rates)

    return df

if __name__ == "__main__":
    processed_df = process_adult_data_currencies()
    print("\nProcessed DataFrame (first 5 rows):")
    print(processed_df.head())
    print("\nDataFrame information after processing:")
    processed_df.info()
    print(processed_df)
