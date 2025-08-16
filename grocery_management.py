import streamlit as st
import psycopg2
from app import admin_login, inventory, sales, analysis, expired

def connect_db():
    return psycopg2.connect(
        host="localhost",
        database="grocery_store",
        user="postgres",
        password="dristi@06"
    )

def main():
    conn = connect_db()

    st.title("Grocery Management System")

    if 'logged_in' not in st.session_state:
        st.session_state['logged_in'] = False

    if not st.session_state['logged_in']:
        admin_login.admin_login()


    if st.session_state['logged_in']:
        st.sidebar.title("Navigation")
       
        choice = st.sidebar.radio(
            "Go to",
            ["Inventory Management", "Sales Management", "Analysis", "Remove Expired Products", "Logout"]
        )

  
        if choice == "Inventory Management":
            st.header("Inventory Management")
            inventory.view_inventory(conn)
            inventory.check_inventory_levels(conn)

        elif choice == "Sales Management":
            st.header("Sales Management")
            sales.manage_sales(conn)

   
        elif choice == "Analysis":
            st.header("Sales Analysis")
            analysis.sales_analysis(conn)
            analysis.customer_analysis(conn)

        elif choice == "Remove Expired Products":
            st.header("Remove Expired Products")
            expired.remove_expired_products(conn)

        elif choice == "Logout":
            st.session_state['logged_in'] = False
            st.success("Logged out successfully")

    conn.close()

if __name__ == "__main__":
    main()
