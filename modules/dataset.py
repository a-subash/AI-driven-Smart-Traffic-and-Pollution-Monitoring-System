import streamlit as st
import pandas as pd
import plotly.express as px
from utils.data_handler import read_json, append_json_list

def render():
    st.title("📁 Dataset Upload & Analysis")
    st.markdown("Upload internal or third-party datasets (CSV, Excel, JSON).")
    
    st.info("💡 **Hint:** Try uploading the `sample_upload_dataset.csv` located in your project folder to test the visualization features!")

    uploaded_file = st.file_uploader("Choose a file", type=["csv", "xlsx", "json"])
    
    if uploaded_file is not None:
        try:
            filename = uploaded_file.name
            if filename.endswith(".csv"):
                df = pd.read_csv(uploaded_file)
            elif filename.endswith(".xlsx"):
                df = pd.read_excel(uploaded_file)
            elif filename.endswith(".json"):
                df = pd.read_json(uploaded_file)
                
            st.success("✅ File uploaded successfully!")
            
            st.subheader("📋 Data Preview")
            st.dataframe(df.head())
            
            st.divider()
            st.subheader("📊 Automated Results & AI Visualizations")
            
            with st.expander("Show Statistical Summary"):
                st.write(df.describe())
            
            numeric_cols = df.select_dtypes(include=['float64', 'int64']).columns.tolist()
            
            if len(numeric_cols) > 0:
                st.markdown("### Feature Analytics")
                
                col1, col2 = st.columns(2)
                with col1:
                    y_axis = st.selectbox("Select metric to plot (Y-Axis)", numeric_cols)
                with col2:
                    cat_cols = df.select_dtypes(exclude=['float64', 'int64']).columns.tolist()
                    if len(cat_cols) > 0:
                        x_axis = st.selectbox("Select grouping/timeline (X-Axis)", cat_cols)
                    else:
                        x_axis = None
                
                if x_axis:
                    fig = px.bar(df, x=x_axis, y=y_axis, title=f"{y_axis} distribution grouped by {x_axis}", color=x_axis)
                    st.plotly_chart(fig, use_container_width=True)
                    
                    # If date exists, add a trend graph
                    if "date" in df.columns or "timestamp" in df.columns:
                        time_col = "date" if "date" in df.columns else "timestamp"
                        fig2 = px.line(df, x=time_col, y=y_axis, title=f"{y_axis} Trend Over Time", color=x_axis if "area" in df.columns else None, markers=True)
                        st.plotly_chart(fig2, use_container_width=True)
                else:
                    fig = px.histogram(df, x=y_axis, title=f"Distribution of {y_axis}")
                    st.plotly_chart(fig, use_container_width=True)
            
            st.divider()
            
            if st.button("💾 Save Metadata to Database"):
                meta = {
                    "filename": filename,
                    "rows": len(df),
                    "columns": list(df.columns)
                }
                append_json_list("datasets.json", meta)
                st.success("Metadata saved to DB! You can now access references in datasets.json.")
                
        except Exception as e:
            st.error(f"Error processing file: {e}")
            
    st.divider()
    
    st.subheader("📂 Uploaded Datasets Inventory")
    db_datasets = read_json("datasets.json")
    if db_datasets:
        st.table(pd.DataFrame(db_datasets))
    else:
        st.write("No datasets uploaded yet.")
