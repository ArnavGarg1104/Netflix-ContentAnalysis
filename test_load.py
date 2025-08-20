from src.data_preprocessing import load_and_clean_data

df = load_and_clean_data()
print(df.head())
print(df.columns.tolist())