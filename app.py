import streamlit as st
import pandas as pd

st.set_page_config(page_title="ExcelMind AI", page_icon="🤖")
st.title("ExcelMind AI")
st.write("Welcome to ExcelMind AI !!")

st.write("Upload your Excel files to start analysis")

#---- File Uploader ----
uploaded_file = st.file_uploader("Choose an Excel file", accept_multiple_files=False)

if uploaded_file is not None:
    file_name = uploaded_file.name

    try:
        # File Type Detection and Reading
        if file_name.endswith('.csv'):
            df = pd.read_csv(uploaded_file)
        elif file_name.endswith('.xlsx'):
            df = pd.read_excel(uploaded_file)
        else:
            st.error("Unsupported file type. Please upload a .csv or .xlsx file.")
            st.stop()
        
        st.success(f"{file_name} file uploaded successfully!")

        # Display DataFrame
        st.subheader("Data Preview")
        st.dataframe(df.head())

        # ---- Basic Data Information ----
        st.subheader("Data Information")

        left_col, right_col = st.columns([3,1])

        with left_col:
            info_df = pd.DataFrame({
                #"Column Name" : df.columns,
                "Data Type" : df.dtypes.astype(str),
                "Missing Values" : df.isnull().sum()
            })
            st.dataframe(info_df)
    
        with right_col:
            st.metric("Rows", df.shape[0])
            st.metric("Columns", df.shape[1])
    
    except Exception as e:
        st.error("Error Reading the file")
        st.error(str(e))
