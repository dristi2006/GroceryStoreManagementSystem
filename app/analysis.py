import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime, timedelta

def sales_analysis(conn):
    time_range = st.radio("Select time range for analysis", ("Weekly", "Monthly"), key="sales_time_range")

    end_date = datetime.now().date()
    if time_range == "Weekly":
        start_date = end_date - timedelta(weeks=1)
    elif time_range == "Monthly":
        
        month = st.selectbox("Select Month", options=["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"])
        year = st.selectbox("Select Year", options=[datetime.now().year, datetime.now().year - 1])  
        month_number = datetime.strptime(month, "%B").month  
        start_date = datetime(year, month_number, 1).date()
        if month_number == 12:
            end_date = datetime(year + 1, 1, 1).date() - timedelta(days=1) 
        else:
            end_date = datetime(year, month_number + 1, 1).date() - timedelta(days=1)  

    query = """
    SELECT sale_date, SUM(quantity) AS total_sales 
    FROM sales 
    WHERE sale_date BETWEEN %s AND %s
    GROUP BY sale_date 
    ORDER BY sale_date;
    """
    df = pd.read_sql(query, conn, params=(start_date, end_date))

    full_date_range = pd.date_range(start=start_date, end=end_date)
    full_sales_data = pd.DataFrame(full_date_range, columns=['sale_date'])
    full_sales_data = full_sales_data.merge(df, on='sale_date', how='left').fillna(0)

    if full_sales_data.empty:
        st.warning(f"No sales data available for the selected {time_range}.")
        return

   
    plt.figure(figsize=(10, 6))
    plt.plot(full_sales_data['sale_date'], full_sales_data['total_sales'], marker='o')
    plt.title(f'Sales Analysis - {time_range}')
    plt.xlabel('Date')
    plt.ylabel('Total Sales')
    plt.xticks(rotation=45)
    plt.tight_layout()
    st.pyplot(plt)

    st.subheader(f"Sales Data Overview ({time_range})")
    st.dataframe(full_sales_data)

def customer_analysis(conn):
    st.subheader("Customer Purchase Analysis")

    time_range = st.radio("Select time range for analysis", ("Weekly", "Monthly"), key="customer_time_range")

    end_date = datetime.now().date()
    if time_range == "Weekly":
        start_date = end_date - timedelta(weeks=1)
    elif time_range == "Monthly":
       
        month = st.selectbox("Select Month", options=["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"], key="month_selection_customer")
        year = st.selectbox("Select Year", options=[datetime.now().year, datetime.now().year - 1], key="year_selection_customer")
        month_number = datetime.strptime(month, "%B").month  
        start_date = datetime(year, month_number, 1).date()
        if month_number == 12:
            end_date = datetime(year + 1, 1, 1).date() - timedelta(days=1)  
        else:
            end_date = datetime(year, month_number + 1, 1).date() - timedelta(days=1)  

    query = """
    SELECT product_id, SUM(quantity) AS total_purchased 
    FROM sales 
    WHERE sale_date BETWEEN %s AND %s
    GROUP BY product_id 
    ORDER BY product_id;
    """
    df = pd.read_sql(query, conn, params=(start_date, end_date))

    if df.empty:
        st.warning(f"No customer purchase data available for the selected {time_range}.")
        return

    
    plt.figure(figsize=(10, 6))
    plt.bar(df['product_id'], df['total_purchased'], color='blue')
    plt.title(f'Product-wise Purchase Analysis - {time_range}')
    plt.xlabel('Product ID')
    plt.ylabel('Total Purchased')
    plt.xticks(rotation=45)
    plt.tight_layout()
    st.pyplot(plt)

    st.subheader(f"Customer Purchase Data Overview ({time_range})")
    st.dataframe(df)
