import matplotlib.pyplot as plt
import data_processing as dp

def category_sales_chart(df):
    d=dp.category_sales(df)
    fig,ax=plt.subplots(figsize=(6,4))
    ax.bar(d['Category'],d['Sales'])
    ax.set_title('Sales by Category')
    ax.set_xlabel('Category')
    ax.set_ylabel('Sales')
    plt.xticks(rotation=20)
    return fig

def region_sales_chart(df):
    d=dp.region_sales(df)
    fig,ax=plt.subplots(figsize=(6,4))
    ax.pie(d['Sales'],labels=d['Region'],autopct='%1.1f%%')
    ax.set_title('Sales by Region')
    return fig
