import pandas as pd

data = {
    "zip_code": ["90210", "10001", "60601", "77001", "85001", 
                 "30301", "98101", "02101", "33101", "80201"],
    "state": ["CA", "NY", "IL", "TX", "AZ", 
              "GA", "WA", "MA", "FL", "CO"],
    "city": ["Los Angeles", "New York", "Chicago", "Houston", "Phoenix",
             "Atlanta", "Seattle", "Boston", "Miami", "Denver"],
    "sales": [250000, 320000, 180000, 290000, 95000,
              210000, 175000, 230000, 310000, 88000],
    "has_store": [1, 1, 1, 1, 0, 1, 0, 1, 1, 0]
}

df = pd.DataFrame(data)

no_store = df[df["has_store"] == 0].sort_values("sales", ascending=False)
print("=== AREAS WITH NO STORE ===")
print(no_store[["city", "state", "sales"]])

print("\n=== TOP 3 RECOMMENDED NEW STORE LOCATIONS ===")
top3 = no_store.head(3)
for i, row in top3.iterrows():
    print(f"{row['city']}, {row['state']} - Sales: ${row['sales']:,}")

df.to_csv("geospatial_analysis.csv", index=False)
print("\n=== GEOSPATIAL EXPANSION ANALYSIS SUMMARY ===")
print(f"Total regions analyzed: {len(df)}")
print(f"Regions with stores: {df['has_store'].sum()}")
print(f"Regions without stores: {(df['has_store']==0).sum()}")
print(f"Total sales in storeless regions: ${no_store['sales'].sum():,}")
print("\n1. Seattle, WA - $175,000 potential sales")
print("2. Phoenix, AZ - $95,000 potential sales")
print("3. Denver, CO - $88,000 potential sales")
print("\n✅ Saved to geospatial_analysis.csv!")
