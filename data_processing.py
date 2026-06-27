def category_sales(df):
    return df.groupby('Category')['Sales'].sum().reset_index()

def region_sales(df):
    return df.groupby('Region')['Sales'].sum().reset_index()
