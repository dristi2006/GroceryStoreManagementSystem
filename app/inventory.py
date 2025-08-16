import streamlit as st
import psycopg2
import pandas as pd
from datetime import datetime

def view_inventory(conn):
    cur = conn.cursor()

    cur.execute("SELECT * FROM inventory")
    rows = cur.fetchall()
    
    column_names = [desc[0] for desc in cur.description]

    df = pd.DataFrame(rows, columns=column_names)

    st.write("### Current Inventory")
    st.dataframe(df)  
    
    st.write("### Add Inventory Item")
    add_product_form(conn)

    st.write("### Update Inventory Item")
    update_product_form(conn)

    st.write("### Remove Inventory Item")
    remove_product_form(conn)

    cur.close()

def add_product_form(conn):
    product_id = st.number_input("Enter Product ID:", min_value=1, key="add_product_id")
    product_name = st.text_input("Enter Product Name:", key="add_product_name")
    category = st.text_input("Enter Category:", key="add_category")
    brand = st.text_input("Enter Brand:", key="add_brand")
    price = st.number_input("Enter Price:", format="%0.2f", key="add_price")
    stock_quantity = st.number_input("Enter Stock Quantity:", min_value=0, key="add_stock_quantity")
    unit = st.selectbox("Select Stock Unit:", ["kg", "g", "l", "ml", "pcs"], key="add_unit")
    supplier = st.text_input("Enter Supplier:", key="add_supplier")
    expiry_date = st.date_input("Enter Expiry Date:", datetime.today(), key="add_expiry_date")
    discount = st.number_input("Enter Discount (%):", format="%0.2f", key="add_discount")
    location = st.text_input("Enter Location:", key="add_location")

    if st.button("Add Inventory Item", key="add_inventory_button"):
        if product_id and product_name and category and brand and price and stock_quantity and unit and supplier and expiry_date and discount and location:
            try:
                add_inventory(conn, product_id, product_name, category, brand, price, stock_quantity, unit, supplier, expiry_date, discount, location)
                st.success("Item added successfully!")
            except psycopg2.IntegrityError:
                conn.rollback()
                st.error("Error: Product ID already exists. Please enter a unique Product ID.")
        else:
            st.error("Error: Please fill in all required fields.")

def update_product_form(conn):
    update_id = st.number_input("Enter Product ID to update:", min_value=1, key="update_product_id")
    field = st.selectbox("Select field to update:", ["price", "stock_quantity", "unit", "supplier", "location"], key="update_field")
    new_value = st.text_input("Enter new value:", key="update_value")

    if st.button("Update Inventory", key="update_inventory_button"):
        if update_id and field and new_value:
            try:
                cur = conn.cursor()
                cur.execute("SELECT * FROM inventory WHERE product_id = %s::VARCHAR", (str(update_id),))
                if cur.fetchone():
                    update_inventory(conn, update_id, field, new_value)
                    st.success("Inventory updated successfully!")
                else:
                    st.error("Error: Product ID not found in the database.")
            except Exception as e:
                st.error(f"Error: {e}")
        else:
            st.error("Error: Please enter all required fields.")

def remove_product_form(conn):
    remove_id = st.number_input("Enter Product ID to remove:", min_value=1, key="remove_product_id")
    
    if st.button("Remove Inventory Item", key="remove_inventory_button"):
        if remove_id:
            try:
                cur = conn.cursor()
                cur.execute("SELECT * FROM inventory WHERE product_id = %s::VARCHAR", (str(remove_id),))
                if cur.fetchone():
                    remove_inventory(conn, remove_id)
                    st.success("Inventory item removed successfully!")
                else:
                    st.error("Error: Product ID not found in the database.")
            except Exception as e:
                st.error(f"Error: {e}")
        else:
            st.error("Error: Please enter the Product ID.")

def update_inventory(conn, product_id, field, new_value):
    cur = conn.cursor()
    product_id = str(product_id)

    if field in ["price", "stock_quantity", "unit", "supplier", "location"]:
        query = f"UPDATE inventory SET {field} = %s WHERE product_id = %s::VARCHAR"
        cur.execute(query, (new_value, product_id))
        conn.commit()
    else:
        st.error("Invalid field selected for update.")
    cur.close()

def add_inventory(conn, product_id, product_name, category, brand, price, stock_quantity, unit, supplier, expiry_date, discount, location):
    cur = conn.cursor()
    product_id = str(product_id)

    query = """INSERT INTO inventory (product_id, product_name, category, brand, price, stock_quantity, unit, supplier, expiry_date, discount, location)
               VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"""
    cur.execute(query, (product_id, product_name, category, brand, price, stock_quantity, unit, supplier, expiry_date, discount, location))
    conn.commit()
    cur.close()

def remove_inventory(conn, product_id):
    cur = conn.cursor()
    product_id = str(product_id)

    query = "DELETE FROM inventory WHERE product_id = %s::VARCHAR"
    cur.execute(query, (product_id,))
    conn.commit()
    cur.close()

def check_inventory_levels(conn):
    cur = conn.cursor()
    
    cur.execute("SELECT * FROM inventory WHERE stock_quantity < 5")
    low_stock_items = cur.fetchall()

    if low_stock_items:
        st.write("### Low Stock Items")
        st.dataframe(low_stock_items)
    else:
        st.write("### All items are sufficiently stocked.")

    cur.close()
