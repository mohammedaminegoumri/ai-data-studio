import streamlit as st
import pandas as pd
import plotly.express as px
from io import BytesIO

st.set_page_config(page_title='AI Data Studio', layout='wide', page_icon='📊')

st.title('📊 AI Data Studio')
st.subheader('Your Intelligent Power BI Alternative')
st.caption('AI-powered data cleaning, insights & dashboard building')

# Sidebar
with st.sidebar:
    st.header('Navigation')
    step = st.radio('Go to:', ['1. Upload Data', '2. Clean & Prepare', '3. Explore & Visualize', '4. Build Dashboard'])

if 'df' not in st.session_state:
    st.session_state.df = None

# Step 1: Upload
if step == '1. Upload Data':
    st.header('Upload Your Data')
    uploaded_file = st.file_uploader('Choose CSV or Excel file', type=['csv', 'xlsx', 'xls'])
    if uploaded_file:
        try:
            if uploaded_file.name.endswith('.csv'):
                df = pd.read_csv(uploaded_file)
            else:
                df = pd.read_excel(uploaded_file)
            st.session_state.df = df
            st.success(f'✅ Loaded {df.shape[0]:,} rows and {df.shape[1]} columns')
            st.dataframe(df.head(), use_container_width=True)
        except Exception as e:
            st.error(f'Error loading file: {e}')

elif step == '2. Clean & Prepare' and st.session_state.df is not None:
    st.header('AI Data Cleaning & Preparation')
    df = st.session_state.df
    
    col1, col2 = st.columns(2)
    with col1:
        st.subheader('Dataset Info')
        st.write(f'**Shape:** {df.shape[0]:,} rows × {df.shape[1]} columns')
        st.write(f'**Missing Values:** {df.isnull().sum().sum()}')
        
    with col2:
        if st.button('🪄 Run Smart AI Cleaning', type='primary'):
            with st.spinner('AI is analyzing and cleaning your data...'):
                # Basic smart cleaning for MVP
                df_clean = df.copy()
                # Auto convert data types
                for col in df_clean.columns:
                    if df_clean[col].dtype == 'object':
                        try:
                            df_clean[col] = pd.to_datetime(df_clean[col])
                        except:
                            try:
                                df_clean[col] = pd.to_numeric(df_clean[col], errors='ignore')
                            except:
                                pass
                # Fill numeric nulls with median
                numeric_cols = df_clean.select_dtypes(include=['number']).columns
                df_clean[numeric_cols] = df_clean[numeric_cols].fillna(df_clean[numeric_cols].median())
                st.session_state.df = df_clean
                st.success('✅ AI Cleaning completed!')
                st.rerun()
    
    st.dataframe(st.session_state.df.head(), use_container_width=True)

elif step == '3. Explore & Visualize' and st.session_state.df is not None:
    st.header('Exploratory Analysis & AI Visualizations')
    df = st.session_state.df
    
    # Auto suggestions
    st.subheader('Recommended Charts')
    num_cols = df.select_dtypes(include=['number']).columns.tolist()
    cat_cols = df.select_dtypes(include=['object', 'category']).columns.tolist()
    
    if num_cols and len(num_cols) >= 1:
        col = st.selectbox('Select numeric column for distribution', num_cols)
        fig = px.histogram(df, x=col, title=f'Distribution of {col}')
        st.plotly_chart(fig, use_container_width=True)
    
    if len(cat_cols) > 0 and len(num_cols) > 0:
        cat = st.selectbox('Categorical column', cat_cols, key='cat1')
        num = st.selectbox('Numeric column', num_cols, key='num1')
        fig = px.bar(df, x=cat, y=num, title=f'{num} by {cat}')
        st.plotly_chart(fig, use_container_width=True)

elif step == '4. Build Dashboard' and st.session_state.df is not None:
    st.header('🎨 Build Your Dashboard')
    st.info('🚧 Advanced dashboard builder with custom layouts coming soon!')
    st.balloons()

else:
    st.info('👆 Please upload a dataset to get started.')

st.divider()
st.caption('🚀 AI Data Studio by Mohammed Amine Goumri | The future of intelligent data analytics')