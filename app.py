import pandas as pd
import streamlit as st 
import plotly.express as px

st.title("Welcome to the Python Data Explorer!")
st.write("This is a simple web application that allows you to explore your data using Python and Streamlit.")
uploaded_file = st.file_uploader("Choose a CSV file", type="csv")


if uploaded_file is not None:
    try:
         df = pd.read_csv(uploaded_file)
    except Exception as e:
        st.error(f"Could not read the file: {e}")
    st.subheader("Data Preview:")
    st.dataframe(df.head())
    st.subheader("Rows and Columns: ")
    st.write(df.shape)
    st.subheader("Column Information:")
    st.write(df.dtypes)
    st.subheader("Data Summary:")
    st.write(df.describe()) 
    st.subheader("Missing Values")
    st.write(df.isnull().sum())

    selected_column = st.selectbox("Select a column to visualize", df.columns)

    if pd.api.types.is_numeric_dtype(df[selected_column]):
        st.subheader(f"Histogram of {selected_column}")
        st.bar_chart(df[selected_column].value_counts().sort_index())
    else:
        st.subheader(f"Value Counts of {selected_column}")
        st.bar_chart(df[selected_column].value_counts())
#Filtering and Sorting
    filter_column = st.selectbox("Select a column to filter", df.columns)
    unique_values = df[filter_column].unique()
    filter_value = st.selectbox(f"Select a value from {filter_column} to filter", unique_values)
    filtered_df = df[df[filter_column] == filter_value]
    st.subheader(f"Filtered Data by {filter_column} = {filter_value}")
    st.dataframe(filtered_df)
    csv = filtered_df.to_csv(index=False)
    st.download_button("Download CSV", data=csv, file_name="filtered_data.csv", mime="text/csv")

    sort_column = st.selectbox("Select a column to sort", df.columns)
    sort_order = st.radio("Select sort order", ("Ascending", "Descending"))
    ascending = sort_order == "Ascending"
    sorted_df = df.sort_values(by=sort_column, ascending=ascending)
    st.subheader(f"Data sorted by {sort_column} ({sort_order})")
    st.dataframe(sorted_df)

    chart_type = st.selectbox("Select a chart type", ["Histogram", "Scatter Plot", "Line Chart", "Bar Chart"])
    if chart_type == "Histogram":
        selected_column = st.selectbox("Select a column", df.columns)
        fig = px.histogram(df, x=selected_column)
        st.plotly_chart(fig)
    elif chart_type == "Scatter Plot":
        selected_column = st.selectbox("Select a column", df.columns)
        fig = px.scatter(df, x=selected_column)
        st.plotly_chart(fig)
    elif chart_type == "Line Chart":
        selected_column = st.selectbox("Select a column", df.columns)
        fig = px.line(df, x=selected_column)
        st.plotly_chart(fig)
    elif chart_type == "Bar Chart":
        selected_column = st.selectbox("Select a column", df.columns)
        fig = px.bar(df, x=selected_column)
        st.plotly_chart(fig)
    

    csv = filtered_df.to_csv(index=False)
    st.download_button("Download CSV", data=csv, file_name="filtered_data.csv", mime="text/csv")