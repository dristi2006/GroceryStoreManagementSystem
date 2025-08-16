import streamlit as st
from datetime import datetime

def remove_expired_products(conn):
    current_date = datetime.now().date()

 
    fetch_query = "SELECT * FROM inventory WHERE expiry_date < %s"
    
    cur = conn.cursor()
    cur.execute(fetch_query, (current_date,))
    expired_products = cur.fetchall() 

    if expired_products:
        
        st.write("Expired Products to be removed:")
        for product in expired_products:
            st.write(f"Product ID: {product[0]}, Name: {product[1]}, Expiry Date: {product[7]}")

        
        delete_query = "DELETE FROM inventory WHERE expiry_date < %s"
        cur.execute(delete_query, (current_date,))
        conn.commit()

        st.success("Expired products removed successfully.")
    else:
        st.info("No expired products to remove.")

    cur.close()
