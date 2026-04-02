import streamlit as st
import pandas as pd

#Create DataFrame (common for both tasks)
data = {
    "Product": ["Laptop", "Shirt", "Mobile", "Shoe", "Tablet","SmartWatch"],
    "Category": ["Electronics", "Clothing", "Electronics", "Clothing", "Electronics", "Electronics"],
    "Sales": [10000, 300, 4000, 950, 6000, 3500]
}

df = pd.DataFrame(data)

#Task 1 — Build the App
def task1():
    st.title("Sales Dashboard - Task 1")
    st.subheader("Filter product sales by category")

    categories = df["Category"].unique()
    selected_category = st.selectbox("Select Category", categories)

    filtered_df = df[df["Category"] == selected_category]

    st.dataframe(filtered_df)

#Task 2 — Add a Sidebar
def task2():
    st.title("Sales Dashboard - Task 2")

    st.sidebar.header("Filter Options")
    selected_category = st.sidebar.selectbox(
        "Select Category",
        df["Category"].unique()
    )

    filtered_df = df[df["Category"] == selected_category]

    st.write(f"### Showing data for: {selected_category}")
    st.dataframe(filtered_df)

    st.write("### Sales Trend")
    st.line_chart(filtered_df.set_index("Product")["Sales"])

#Select the Task
choice = st.sidebar.selectbox("Choose Task", ["Task 1", "Task 2"])

if choice == "Task 1":
    task1()
else:
    task2()