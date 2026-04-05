import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_excel('gymfit.xlsx')
pd.set_option('display.max_rows',None)
pd.set_option('display.max_columns',None)
pd.set_option('display.width',None)

df_mean = df['Price_EGP'].mean()
df_max = df['Price_EGP'].max()
df_min = df['Price_EGP'].min()
df_median = df['Price_EGP'].median()
df_std = df['Price_EGP'].std()

df_local = df[df['Origin'] == 'Local']
df_global = df[df['Origin']=='International']
df_local_std = df_local['Price_EGP'].std()
df_local_mean = df_local['Price_EGP'].mean()
df_global_std = df_global['Price_EGP'].std()
df_global_mean = df_global['Price_EGP'].mean()

max_reslut = df.sort_values('Price_EGP',ascending=False)
max_row = max_reslut.iloc[0:6]
#print(max_row) # max five
min_reslut = df.sort_values('Price_EGP',ascending=True)
min_row = min_reslut.iloc[0:6]
#print(min_row) # min five

category_count = df.groupby('Category')['Product'].count()
category_mean = df.groupby('Category')['Price_EGP'].mean()

plt.figure(figsize=(8,6))
category_count.plot(kind='bar', color='skyblue')
plt.title('Number of Products per Category')
plt.xlabel('Category')
plt.ylabel('Count')
plt.xticks(rotation=45)
plt.tight_layout()
#plt.show()

plt.figure(figsize=(8,6))
df.boxplot(column='Price_EGP', by='Category')
plt.title('Price Distribution by Category')
plt.suptitle('')
plt.xlabel('Category')
plt.ylabel('Price (EGP)')
plt.xticks(rotation=45)
plt.tight_layout()
#plt.show()


brand = df.groupby('Brand').agg(
    brand_products = ('Product','count'),
    brand_sum = ('Price_EGP','sum'),
    brand_avg = ('Price_EGP','mean')
)
brand = brand.sort_values('brand_sum')

plt.figure(figsize=(8,8))
brand['brand_products'].plot(kind='pie', labels=brand.index, autopct='%1.1f%%')
plt.title('Market Share by Brand')
plt.ylabel('')
plt.tight_layout()
#plt.show()

origin_category = df.groupby(['Category','Origin'])['Product'].count().unstack().fillna(0)
origin_category.plot(kind='bar', stacked=True, figsize=(10,6))
plt.title('Local vs International Products per Category')
plt.xlabel('Category')
plt.ylabel('Count')
plt.xticks(rotation=45)
plt.tight_layout()
#plt.show()

# Export tables to Excel
with pd.ExcelWriter("final_market_report.xlsx") as writer:
    max_row.to_excel(writer, sheet_name="Top Expensive", index=False)
    min_row.to_excel(writer, sheet_name="Top Cheap", index=False)
    category_count.reset_index().to_excel(writer, sheet_name="Category Counts", index=False)
    category_mean.reset_index().to_excel(writer, sheet_name="Category Mean Prices", index=False)
    brand.reset_index().to_excel(writer, sheet_name="Brand Analysis", index=False)
    origin_category.reset_index().to_excel(writer, sheet_name="Origin Comparison", index=False)

# Export CSVs
max_row.to_csv("top_expensive.csv", index=False)
min_row.to_csv("top_cheap.csv", index=False)
category_count.reset_index().to_csv("category_counts.csv", index=False)
category_mean.reset_index().to_csv("category_mean.csv", index=False)
brand.reset_index().to_csv("brand_analysis.csv", index=False)
origin_category.reset_index().to_csv("origin_comparison.csv", index=False)

# Save plots as PNG
plt.figure(figsize=(8,6))
category_count.plot(kind='bar', color='skyblue')
plt.title('Number of Products per Category')
plt.savefig("category_counts.png")

plt.figure(figsize=(8,6))
df.boxplot(column='Price_EGP', by='Category')
plt.title('Price Distribution by Category')
plt.suptitle('')
plt.savefig("category_boxplot.png")

plt.figure(figsize=(8,8))
brand['brand_products'].plot(kind='pie', labels=brand.index, autopct='%1.1f%%')
plt.title('Market Share by Brand')
plt.savefig("brand_piechart.png")

origin_category.plot(kind='bar', stacked=True, figsize=(10,6))
plt.title('Local vs International Products per Category')
plt.savefig("origin_stackedbar.png")





