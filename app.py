import streamlit as st
import data_loader as dl
import data_processing as dp
import charts

st.set_page_config(page_title='Sales Dashboard',layout='wide')
st.title('📊 Sales Analysis Dashboard')

df=dl.load_data('sales_data.xlsx')

st.sidebar.header('Filters')
category=st.sidebar.multiselect('Category',sorted(df['Category'].unique()),default=list(df['Category'].unique()))
region=st.sidebar.multiselect('Region',sorted(df['Region'].unique()),default=list(df['Region'].unique()))

f=df[df['Category'].isin(category)&df['Region'].isin(region)]

c1,c2,c3=st.columns(3)
c1.metric('Total Sales',f"₹{f['Sales'].sum():,.0f}")
c2.metric('Total Profit',f"₹{f['Profit'].sum():,.0f}")
c3.metric('Orders',len(f))

st.pyplot(charts.category_sales_chart(f))
st.pyplot(charts.region_sales_chart(f))

st.download_button('Download Filtered CSV',f.to_csv(index=False),'filtered_sales.csv','text/csv')
