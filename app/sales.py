import streamlit as st
import psycopg2
from datetime import datetime
from .analysis import sales_analysis, customer_analysis 

def check_stock(conn, product_id):
    query = "SELECT stock_quantity FROM inventory WHERE product_id = %s"
    cur = conn.cursor()
    cur.execute(query, (str(product_id),))
    result = cur.fetchone()
    cur.close()
    
    if result:
        return result[0]
    return None

def record_sale(conn, product_id, quantity):
    available_stock = check_stock(conn, product_id)
    
    if available_stock is None:
        st.error(f"Product ID {product_id} does not exist in inventory.")
        return
    elif quantity > available_stock:
        st.warning(f"Only {available_stock} units available for product ID {product_id}.")
        return
    else:
        query = "INSERT INTO sales (product_id, quantity, sale_date) VALUES (%s, %s, %s)"
        cur = conn.cursor()
        cur.execute(query, (str(product_id), quantity, datetime.now().date()))
        conn.commit()

        update_inventory_after_sale(conn, product_id, quantity)
        cur.close()

        st.success(f"Recorded sale for product {product_id} with quantity {quantity}. {available_stock - quantity} units left.")

        sales_analysis(conn)
        customer_analysis(conn)

def update_inventory_after_sale(conn, product_id, quantity):
    query = "UPDATE inventory SET stock_quantity = stock_quantity - %s WHERE product_id = %s"
    cur = conn.cursor()
    cur.execute(query, (quantity, str(product_id)))
    conn.commit()
    cur.close()

def check_product_exists(conn, product_id):
    query = "SELECT COUNT(*) FROM inventory WHERE product_id = %s"
    cur = conn.cursor()
    cur.execute(query, (str(product_id),)) 
    count = cur.fetchone()[0]
    cur.close()
    return count > 0

def manage_sales(conn):
    st.subheader("Manage Sales")
    
    product_id = st.number_input("Product ID", min_value=1, step=1)
    quantity = st.number_input("Quantity Sold", min_value=1, step=1)

    customer_name = st.text_input("Customer Name")
    customer_id = st.text_input("Customer ID")
    sale_date = st.date_input("Sale Date", datetime.now().date())

    if st.button("Record Sale"):
        if all([product_id, quantity, customer_name, customer_id, sale_date]):
            if check_product_exists(conn, int(product_id)):  
                record_sale(conn, int(product_id), quantity)  
            else:
                st.error(f"Product ID {product_id} does not exist in inventory.")
        else:
            st.error("Error: Please fill in all required fields.")
