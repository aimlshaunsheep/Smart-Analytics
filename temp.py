import pandas as pd
import numpy as np
import streamlit as st
from datetime import datetime
import time

# Page configuration must be the FIRST Streamlit command
st.set_page_config(
    page_title="Smartphone Analytics Pro",
    page_icon="📱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for stunning UI
st.markdown("""
    <style>
        /* Import Google Font */
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap');
        
        * {
            font-family: 'Inter', sans-serif;
        }
        
        /* Main background with gradient */
        .stApp {
            background: linear-gradient(135deg, #0a0e1a 0%, #141929 50%, #1a2035 100%);
        }
        
        /* Glass morphism cards */
        .glass-card {
            background: rgba(255, 255, 255, 0.05);
            backdrop-filter: blur(10px);
            -webkit-backdrop-filter: blur(10px);
            border-radius: 20px;
            border: 1px solid rgba(255, 255, 255, 0.1);
            padding: 25px;
            margin: 15px 0;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
            transition: all 0.3s ease;
        }
        .glass-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 12px 40px rgba(108, 99, 255, 0.2);
            border-color: rgba(108, 99, 255, 0.3);
        }
        
        /* Headers with gradient */
        h1, h2, h3, h4 {
            background: linear-gradient(135deg, #ffffff 0%, #a8b2d1 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            font-weight: 700 !important;
            letter-spacing: -0.5px;
        }
        
        /* Custom divider colors */
        .custom-divider {
            height: 3px;
            background: linear-gradient(90deg, #6c63ff, #ff6b9d, #ffd93d);
            border-radius: 10px;
            margin: 20px 0;
        }
        
        /* File uploader styling */
        .stFileUploader {
            background: rgba(255, 255, 255, 0.05);
            border: 2px dashed #6c63ff;
            border-radius: 20px;
            padding: 40px;
            transition: all 0.3s ease;
        }
        .stFileUploader:hover {
            border-color: #ff6b9d;
            background: rgba(108, 99, 255, 0.05);
        }
        
        /* Dataframe styling */
        .dataframe {
            background: rgba(255, 255, 255, 0.05) !important;
            border-radius: 15px !important;
            border: 1px solid rgba(255, 255, 255, 0.1) !important;
            color: #e6e6e6 !important;
        }
        .dataframe thead tr th {
            background: linear-gradient(135deg, #6c63ff, #5a52d5) !important;
            color: white !important;
            font-weight: 600 !important;
            padding: 12px !important;
        }
        .dataframe tbody tr:hover {
            background: rgba(108, 99, 255, 0.1) !important;
        }
        
        /* Success/Info messages */
        .stAlert {
            border-radius: 15px !important;
            border-left: 4px solid #6c63ff !important;
        }
        
        /* Spinner */
        .stSpinner {
            border-color: #6c63ff !important;
        }
        
        /* Status indicators */
        .status-badge {
            display: inline-block;
            padding: 6px 14px;
            border-radius: 20px;
            font-size: 12px;
            font-weight: 600;
            letter-spacing: 0.5px;
        }
        .status-success {
            background: linear-gradient(135deg, #00b894, #00a381);
            color: white;
        }
        .status-processing {
            background: linear-gradient(135deg, #fdcb6e, #fdcb6e);
            color: #2d3436;
        }
        
        /* Sidebar styling */
        .css-1d391kg {
            background: linear-gradient(180deg, #0a0e1a 0%, #141929 100%);
            border-right: 1px solid rgba(255, 255, 255, 0.05);
        }
        
        /* Buttons */
        .stButton > button {
            background: linear-gradient(135deg, #6c63ff 0%, #5a52d5 100%);
            color: white;
            border: none;
            border-radius: 12px;
            padding: 12px 30px;
            font-weight: 600;
            transition: all 0.3s ease;
            box-shadow: 0 4px 15px rgba(108, 99, 255, 0.3);
            width: 100%;
        }
        .stButton > button:hover {
            transform: translateY(-2px) scale(1.02);
            box-shadow: 0 8px 25px rgba(108, 99, 255, 0.5);
        }
        
        /* Metrics */
        .metric-box {
            background: rgba(255, 255, 255, 0.05);
            border-radius: 15px;
            padding: 20px;
            text-align: center;
            border: 1px solid rgba(255, 255, 255, 0.1);
            transition: all 0.3s ease;
        }
        .metric-box:hover {
            transform: scale(1.05);
            border-color: #6c63ff;
        }
        .metric-value {
            font-size: 32px;
            font-weight: 700;
            background: linear-gradient(135deg, #6c63ff, #ff6b9d);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
        .metric-label {
            color: #8892b0;
            font-size: 14px;
            margin-top: 5px;
        }
        
        /* Expander */
        .streamlit-expanderHeader {
            background: rgba(255, 255, 255, 0.05) !important;
            border-radius: 12px !important;
            color: #e6e6e6 !important;
            font-weight: 600 !important;
        }
        .streamlit-expanderContent {
            background: rgba(255, 255, 255, 0.02) !important;
            border-radius: 0 0 12px 12px !important;
        }
        
        /* ==================== STYLED REPORT BOXES ==================== */
        .report-container {
            background: linear-gradient(135deg, rgba(255, 255, 255, 0.03), rgba(255, 255, 255, 0.01));
            border-radius: 16px;
            padding: 25px;
            margin: 20px 0;
            border: 1px solid rgba(255, 255, 255, 0.06);
            box-shadow: 0 4px 20px rgba(0, 0, 0, 0.2);
        }
        
        .report-title {
            font-size: 18px;
            font-weight: 700;
            margin-bottom: 15px;
            padding-bottom: 10px;
            border-bottom: 2px solid rgba(108, 99, 255, 0.3);
            display: flex;
            align-items: center;
            gap: 10px;
        }
        
        .report-title .icon {
            font-size: 22px;
        }
        
        .report-item {
            padding: 8px 12px;
            margin: 4px 0;
            border-radius: 8px;
            background: rgba(255, 255, 255, 0.02);
            transition: all 0.2s ease;
            display: flex;
            align-items: center;
            gap: 10px;
        }
        
        .report-item:hover {
            background: rgba(255, 255, 255, 0.05);
            transform: translateX(5px);
        }
        
        .report-item .bullet {
            color: #6c63ff;
            font-weight: 700;
            font-size: 18px;
        }
        
        .report-item .label {
            color: #8892b0;
            font-weight: 500;
            min-width: 120px;
        }
        
        .report-item .value {
            color: #e6e6e6;
            font-weight: 600;
        }
        
        .report-item .highlight {
            color: #6c63ff;
            font-weight: 700;
        }
        
        .report-item .success {
            color: #00b894;
            font-weight: 700;
        }
        
        .report-item .warning {
            color: #fdcb6e;
            font-weight: 700;
        }
        
        .report-item .danger {
            color: #ff6b9d;
            font-weight: 700;
        }
        
        .report-divider {
            height: 1px;
            background: linear-gradient(90deg, rgba(108, 99, 255, 0.3), transparent);
            margin: 10px 0;
        }
        
        .report-badge {
            display: inline-block;
            padding: 2px 12px;
            border-radius: 20px;
            font-size: 11px;
            font-weight: 600;
            letter-spacing: 0.5px;
            background: rgba(108, 99, 255, 0.2);
            color: #6c63ff;
            margin-left: 8px;
        }
        
        .report-badge.success {
            background: rgba(0, 184, 148, 0.2);
            color: #00b894;
        }
        
        .report-badge.warning {
            background: rgba(253, 203, 110, 0.2);
            color: #fdcb6e;
        }
        
        .report-badge.danger {
            background: rgba(255, 107, 157, 0.2);
            color: #ff6b9d;
        }
        
        .stats-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
            gap: 15px;
            margin: 15px 0;
        }
        
        .stat-card {
            background: rgba(255, 255, 255, 0.03);
            border-radius: 12px;
            padding: 15px;
            text-align: center;
            border: 1px solid rgba(255, 255, 255, 0.05);
            transition: all 0.3s ease;
        }
        
        .stat-card:hover {
            transform: translateY(-3px);
            border-color: rgba(108, 99, 255, 0.3);
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
        }
        
        .stat-card .stat-value {
            font-size: 28px;
            font-weight: 700;
            background: linear-gradient(135deg, #6c63ff, #ff6b9d);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
        
        .stat-card .stat-label {
            color: #8892b0;
            font-size: 12px;
            margin-top: 5px;
        }
        
        .upload-stats {
            display: flex;
            gap: 20px;
            padding: 15px 0;
            flex-wrap: wrap;
        }
    </style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown("""
        <div style="text-align: center; padding: 20px 0;">
            <div style="font-size: 36px;">📱</div>
            <h2 style="margin: 10px 0 5px 0;">Smart Analytics</h2>
            <p style="color: #8892b0; font-size: 14px;">Intelligent Data Processing</p>
            <div class="custom-divider"></div>
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown("### Quick Actions")
    
    st.markdown("""
        <div style="background: rgba(255,255,255,0.03); padding: 15px; border-radius: 12px; margin: 10px 0;">
            <div style="display: flex; justify-content: space-between; padding: 5px 0;">
                <span style="color: #8892b0;">System Status</span>
                <span class="status-badge status-success">● Online</span>
            </div>
            <div style="display: flex; justify-content: space-between; padding: 5px 0;">
                <span style="color: #8892b0;">Processing</span>
                <span class="status-badge status-processing">⟳ Ready</span>
            </div>
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    st.caption("Powered by Streamlit")
    st.caption("Version 2.0")

# Main content
st.markdown("""
    <div style="text-align: center; padding: 20px 0 0px 0;">
        <h1 style="font-size: 55px; margin-bottom: 15px;">📱 Smartphone Data Analytics</h1>
        <p style="color: #8892b0; font-size: 18px; margin-bottom: 0px;">Transform your raw data into actionable insights</p>
    </div>
""", unsafe_allow_html=True)
st.markdown('<div style="height: 50px;"></div>', unsafe_allow_html=True)

# File uploader
uploaded_file = st.file_uploader(
    "Upload your CSV file",
    type="csv",
    help="Supported formats: CSV"
)

if uploaded_file is not None:
    upload_start_time = time.time()
    file_size_bytes = uploaded_file.size
    file_size_kb = file_size_bytes / 1024
    file_size_mb = file_size_kb / 1024
    
    file_content = uploaded_file.read()
    upload_end_time = time.time()
    upload_duration = upload_end_time - upload_start_time
    upload_speed_mbps = (file_size_bytes * 8) / (upload_duration * 1_000_000) if upload_duration > 0 else 0
    
    uploaded_file.seek(0)
    
    st.markdown("""
        <div class="glass-card">
            <h4 style="margin-bottom: 15px;">File Upload Statistics</h4>
            <div class="upload-stats">
    """, unsafe_allow_html=True)
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown(f"""
            <div class="metric-box">
                <div class="metric-value">{file_size_mb:.2f}</div>
                <div class="metric-label">File Size (MB)</div>
            </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown(f"""
            <div class="metric-box">
                <div class="metric-value">{file_size_kb:.0f}</div>
                <div class="metric-label">File Size (KB)</div>
            </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown(f"""
            <div class="metric-box">
                <div class="metric-value">{upload_duration:.2f}</div>
                <div class="metric-label">Upload Time (s)</div>
            </div>
        """, unsafe_allow_html=True)
    with col4:
        speed_display = f"{upload_speed_mbps:.2f}" if upload_speed_mbps > 0 else "N/A"
        st.markdown(f"""
            <div class="metric-box">
                <div class="metric-value">{speed_display}</div>
                <div class="metric-label">Upload Speed (Mbps)</div>
            </div>
        """, unsafe_allow_html=True)
    
    st.markdown('</div></div>', unsafe_allow_html=True)

if uploaded_file is not None:
    # Data Engineering Section
    st.markdown("""
        <div style="margin: 30px 0 20px 0;">
            <h2>⚙️ Data Engineering Pipeline</h2>
            <div class="custom-divider"></div>
        </div>
    """, unsafe_allow_html=True)
    
    df = pd.read_csv(uploaded_file)
    original_rows = df.shape[0]
    original_cols = df.shape[1]
    original_missing = df.isnull().sum().sum()
    
    with st.expander("1. Original Unstructured Data", expanded=True):
        st.markdown("""
            <div style="background: rgba(255, 99, 132, 0.1); padding: 10px; border-radius: 10px; border-left: 4px solid #ff6b9d; margin-bottom: 15px;">
                <span style="color: #ff6b9d; font-weight: 600;"> Raw data before processing</span>
            </div>
        """, unsafe_allow_html=True)
        st.dataframe(df, use_container_width=True)
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.markdown(f"""
                <div class="metric-box">
                    <div class="metric-value">{original_rows}</div>
                    <div class="metric-label">Total Rows</div>
                </div>
            """, unsafe_allow_html=True)
        with col2:
            st.markdown(f"""
                <div class="metric-box">
                    <div class="metric-value">{original_cols}</div>
                    <div class="metric-label">Total Columns</div>
                </div>
            """, unsafe_allow_html=True)
        with col3:
            st.markdown(f"""
                <div class="metric-box">
                    <div class="metric-value">{original_missing}</div>
                    <div class="metric-label">Missing Values</div>
                </div>
            """, unsafe_allow_html=True)
    
    with st.expander("2. Realigned Data", expanded=False):
        try:
            from data_structuring import shift_misaligned_data
            with st.spinner("Realigning data structure..."):
                realigned_df = shift_misaligned_data(df)
            st.success("Data realigned successfully!")
            st.markdown("""
                <div style="background: rgba(255, 165, 0, 0.1); padding: 10px; border-radius: 10px; border-left: 4px solid #ffa500; margin: 15px 0;">
                    <span style="color: #ffa500; font-weight: 600;"> Data structure has been standardized</span>
                </div>
            """, unsafe_allow_html=True)
            st.dataframe(realigned_df, use_container_width=True)
        except Exception as e:
            st.error(f"Error in realignment: {str(e)}")
    
    with st.expander("3. Restructured Data", expanded=False):
        try:
            from data_structuring import clean_dataset
            with st.spinner("Cleaning and restructuring data..."):
                ndf = clean_dataset(df)
            st.success("Data restructured successfully!")
            st.markdown("""
                <div style="background: rgba(255, 215, 0, 0.1); padding: 10px; border-radius: 10px; border-left: 4px solid #ffd700; margin: 15px 0;">
                    <span style="color: #ffd700; font-weight: 600;"> Data has been cleaned and structured</span>
                </div>
            """, unsafe_allow_html=True)
            st.dataframe(ndf, use_container_width=True)
            
            restructured_rows = ndf.shape[0]
            restructured_cols = ndf.shape[1]
            restructured_missing = ndf.isnull().sum().sum()
            
            col1, col2, col3 = st.columns(3)
            with col1:
                st.markdown(f"""
                    <div class="metric-box">
                        <div class="metric-value">{restructured_rows}</div>
                        <div class="metric-label">Total Rows</div>
                    </div>
                """, unsafe_allow_html=True)
            with col2:
                st.markdown(f"""
                    <div class="metric-box">
                        <div class="metric-value">{restructured_cols}</div>
                        <div class="metric-label">Total Columns</div>
                    </div>
                """, unsafe_allow_html=True)
            with col3:
                st.markdown(f"""
                    <div class="metric-box">
                        <div class="metric-value">{restructured_missing}</div>
                        <div class="metric-label">Missing Values</div>
                    </div>
                """, unsafe_allow_html=True)
        except Exception as e:
            st.error(f"Error in restructuring: {str(e)}")
    
    with st.expander("4. Missing Values Imputed", expanded=False):
        try:
            from missing_value_imputation import impute_missing_value
            with st.spinner("Imputing missing values..."):
                ndf = impute_missing_value(ndf)
            st.success("Missing values imputed successfully using machine learning and grouping! Dataset is now complete.")
            st.markdown("""
                <div style="background: rgba(0, 184, 148, 0.1); padding: 10px; border-radius: 10px; border-left: 4px solid #00b894; margin: 15px 0;">
                    <span style="color: #00b894; font-weight: 600;"> Dataset is now clean and ready for analysis</span>
                </div>
            """, unsafe_allow_html=True)
            st.dataframe(ndf, use_container_width=True)
            
            col1, col2, col3 = st.columns(3)
            with col1:
                st.markdown(f"""
                    <div class="metric-box">
                        <div class="metric-value">{ndf.shape[0]}</div>
                        <div class="metric-label">Total Rows</div>
                    </div>
                """, unsafe_allow_html=True)
            with col2:
                st.markdown(f"""
                    <div class="metric-box">
                        <div class="metric-value">{ndf.shape[1]}</div>
                        <div class="metric-label">Total Columns</div>
                    </div>
                """, unsafe_allow_html=True)
            with col3:
                st.markdown(f"""
                    <div class="metric-box">
                        <div class="metric-value">0</div>
                        <div class="metric-label">Missing Values</div>
                    </div>
                """, unsafe_allow_html=True)
            
            final_rows = ndf.shape[0]
            final_cols = ndf.shape[1]
            final_missing = ndf.isnull().sum().sum()
                
        except Exception as e:
            st.error(f"Error in imputation: {str(e)}")
    
    # Final Report
    st.markdown("""
        <div style="margin: 40px 0 20px 0;">
            <h2> Data Processing Summary Report</h2>
            <div class="custom-divider"></div>
        </div>
    """, unsafe_allow_html=True)
    
    rows_retained = final_rows
    rows_retained_pct = (final_rows / original_rows) * 100 if original_rows > 0 else 0
    missing_imputed = restructured_missing - final_missing
    missing_imputed_pct = (missing_imputed / restructured_missing) * 100 if restructured_missing > 0 else 0
    
    col1, col2= st.columns(2)
    with col1:
        st.markdown(f"""
            <div class="metric-box">
                <div class="metric-value">{rows_retained_pct:.1f}%</div>
                <div class="metric-label">Data Retention Rate</div>
            </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown(f"""
            <div class="metric-box">
                <div class="metric-value">{missing_imputed_pct:.1f}%</div>
                <div class="metric-label">Missing Values Fixed</div>
            </div>
        """, unsafe_allow_html=True)

    
    st.markdown("""
        <div style="background: rgba(255,255,255,0.03); border-radius: 15px; padding: 25px; border: 1px solid rgba(255,255,255,0.05); margin-top: 20px;">
            <h3 style="margin-bottom: 15px;"> Detailed Summary</h3>
    """, unsafe_allow_html=True)
    
    st.markdown(f"""
        <table style="width: 100%; color: #e6e6e6; border-collapse: collapse;">
            <tr style="border-bottom: 1px solid rgba(255,255,255,0.1);">
                <td style="padding: 10px; font-weight: 600;"> Original Dataset</td>
                <td style="padding: 10px;">{original_rows} rows, {original_cols} columns</td>
                <td style="padding: 10px;">{original_missing} missing values</td>
            </tr>
            <tr style="border-bottom: 1px solid rgba(255,255,255,0.1);">
                <td style="padding: 10px; font-weight: 600;"> Restructured Dataset</td>
                <td style="padding: 10px;">{restructured_rows} rows, {restructured_cols} columns</td>
                <td style="padding: 10px;">{restructured_missing} missing values</td>
            </tr>
            <tr style="border-bottom: 1px solid rgba(255,255,255,0.1);">
                <td style="padding: 10px; font-weight: 600;"> Final Clean Dataset</td>
                <td style="padding: 10px;">{final_rows} rows, {final_cols} columns</td>
                <td style="padding: 10px; color: #00b894;">0 missing values ✓</td>
            </tr>
            <tr>
                <td style="padding: 10px; font-weight: 600;"> Improvements</td>
                <td style="padding: 10px; color: #6c63ff;">{rows_retained_pct:.1f}% data retained</td>
                <td style="padding: 10px; color: #6c63ff;">{missing_imputed_pct:.1f}% missing values fixed</td>
            </tr>
        </table>
    """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

    # ==================== DATA ANALYSIS SECTION ====================
    st.markdown("""
        <div style="margin: 40px 0 20px 0;">
            <h2> Data Analysis</h2>
            <div class="custom-divider"></div>
        </div>
         """, unsafe_allow_html=True)

    # Helper function to display styled report
    def display_styled_report(report, title, color="#6c63ff"):
        if not report:
            return
        
        st.markdown(f"""
            <div class="report-container">
                <div class="report-title" style="border-bottom-color: {color}40;">
                    <span class="icon">{icon}</span>
                    {title}
                    <span class="report-badge" style="background: {color}20; color: {color};">Report</span>
                </div>
        """, unsafe_allow_html=True)
        
        # Display stats grid if first lines contain key metrics
        stats_data = []
        regular_lines = []
        
        for line in report:
            if isinstance(line, str) and line.strip():
                if ':' in line and not line.startswith('_'):
                    parts = line.split(':', 1)
                    if len(parts) == 2:
                        stats_data.append((parts[0].strip(), parts[1].strip()))
                    else:
                        regular_lines.append(line)
                else:
                    regular_lines.append(line)
        
        # Show stats in grid
        if stats_data:
            cols = st.columns(min(len(stats_data), 4))
            for idx, (label, value) in enumerate(stats_data):
                with cols[idx % 4]:
                    st.markdown(f"""
                        <div class="stat-card">
                            <div class="stat-value">{value}</div>
                            <div class="stat-label">{label}</div>
                        </div>
                    """, unsafe_allow_html=True)
        
        # Show regular lines with styling
        for line in regular_lines:
            if line.strip():
                if 'reject' in line.lower() or 'significant' in line.lower():
                    st.markdown(f"""
                        <div class="report-item">
                            <span class="bullet">◆</span>
                            <span class="value" style="color: #ff6b9d;">{line}</span>
                        </div>
                    """, unsafe_allow_html=True)
                elif 'p-value' in line.lower() or 'test statistic' in line.lower():
                    st.markdown(f"""
                        <div class="report-item">
                            <span class="bullet">●</span>
                            <span class="value" style="color: #fdcb6e;">{line}</span>
                        </div>
                    """, unsafe_allow_html=True)
                elif 'correlation' in line.lower() or 'top' in line.lower():
                    st.markdown(f"""
                        <div class="report-item">
                            <span class="bullet">✦</span>
                            <span class="value" style="color: #6c63ff;">{line}</span>
                        </div>
                    """, unsafe_allow_html=True)
                elif 'outliers ' in line.lower():
                    st.markdown(f"""
                        <div class="report-item">
                            <span class="bullet">⚠</span>
                            <span class="value" style="color: #fdcb6e;">{line}</span>
                        </div>
                    """, unsafe_allow_html=True)
                elif 'skewness' in line.lower() or 'kurtosis' in line.lower():
                    st.markdown(f"""
                        <div class="report-item">
                            <span class="bullet">📐</span>
                            <span class="value">{line}</span>
                        </div>
                    """, unsafe_allow_html=True)
                elif 'strong correlation' in line.lower() or 'good positive' in line.lower():
                    st.markdown(f"""
                        <div class="report-item">
                            <span class="bullet">✅</span>
                            <span class="value" style="color: #00b894;">{line}</span>
                        </div>
                    """, unsafe_allow_html=True)
                elif line.startswith('_'):
                    continue
                else:
                    st.markdown(f"""
                        <div class="report-item">
                            <span class="bullet">•</span>
                            <span class="value">{line}</span>
                        </div>
                    """, unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)

    # 1. Categorical Univariate Analysis
    with st.expander("1. Univariate Analysis on Categorical Columns", expanded=True):
        st.markdown("""
            <div style="background: rgba(108, 99, 255, 0.1); padding: 10px;  margin-bottom: 50px;">
                <span style="color: #6c63ff; font-weight: 400;"> Analyze the distribution of categorical variables</span>
            </div>
        """, unsafe_allow_html=True)
        
        list_cat = ndf.select_dtypes(include="object").columns.astype("string")
        
        if len(list_cat) > 0:
            col1, col2 = st.columns([1, 2])
            with col1:
                n = st.number_input(
                    "Number of top categories",
                    min_value=1,
                    max_value=50,
                    value=10,
                    step=1,
                    key="cat_n"
                )
            with col2:
                selected_cat = st.selectbox(
                    "Select a categorical column",
                    options=list_cat,
                    index=None,
                    key="cat_select"
                )
            
            # Display the analysis with custom glass boxes
        if selected_cat and n > 0:
            try:
                from EDA import univariate_analysis_categorical
                with st.spinner(f"Analyzing {selected_cat}..."):
                    fig, report = univariate_analysis_categorical(ndf, selected_cat, n)
                
                # Display the chart
                st.plotly_chart(fig, use_container_width=True)
                
                # Create two columns for the glass boxes
                col1, col2 = st.columns(2)
                
                # Extract data from report
                # Since report is a list, we need to parse it
                # Assuming report format from your code:
                # report = ["", "_______________ INFERENCE ___________________", "", 
                #           f"The most occurring {column} is:", "", 
                #           f"  - {i}", ... , "", 
                #           f"With an occurrence of {max_count} times"]
                
                # Extract the most occurring categories and count
                most_occurring_items = []
                max_count = 0
                
                # Parse the report list
                for line in report:
                    if "With an occurrence of" in line:
                        max_count = line.split("With an occurrence of")[1].strip().replace(" times", "")
                    elif "  - " in line:
                        most_occurring_items.append(line.replace("  - ", ""))
                
                # Format the most occurring items
                if len(most_occurring_items) == 1:
                    most_occurring_text = most_occurring_items[0]
                else:
                    most_occurring_text = ", ".join(most_occurring_items)
                
                # Glass Box 1: The highest selling category
                with col1:
                    st.markdown(f"""
                        <div style="
                            background: rgba(108, 99, 255, 0.1);
                            backdrop-filter: blur(10px);
                            -webkit-backdrop-filter: blur(10px);
                            border: 1px solid rgba(108, 99, 255, 0.2);
                            border-radius: 15px;
                            padding: 25px 20px;
                            box-shadow: 0 8px 32px rgba(108, 99, 255, 0.1);
                            height: 100%;
                            display: flex;
                            flex-direction: column;
                            justify-content: center;
                            align-items: center;
                            text-align: center;
                            transition: transform 0.3s ease;
                        "
                        onmouseover="this.style.transform='scale(1.02)'"
                        onmouseout="this.style.transform='scale(1)'"
                        >
                            <div style="
                                font-size: 2.5rem;
                                margin-bottom: 1px;
                            ">
                            </div>
                            <h3 style="
                                color: #6c63ff;
                                font-size: 1.1rem;
                                font-weight: 800;
                                margin: 0 0 1px 0;
                                letter-spacing: 0.5px;
                            ">
                                The Highest Selling {selected_cat}
                            </h3>
                            <div style="
                                font-size: 1.2rem;
                                font-weight: 900;
                                color: #2c3e50;
                                background: linear-gradient(135deg, #6c63ff, #a78bfa);
                                -webkit-background-clip: text;
                                -webkit-text-fill-color: transparent;
                                background-clip: text;
                                animation: pulse 2s infinite;
                                padding: 5px 0;
                            ">
                                {most_occurring_text}
                            </div>
                        </div>
                    """, unsafe_allow_html=True)
                
                # Glass Box 2: The occurrence count
                with col2:
                    st.markdown(f"""
                        <div style="
                            background: rgba(255, 107, 157, 0.1);
                            backdrop-filter: blur(10px);
                            -webkit-backdrop-filter: blur(10px);
                            border: 1px solid rgba(255, 107, 157, 0.2);
                            border-radius: 15px;
                            padding: 10px 10px;
                            box-shadow: 0 8px 32px rgba(255, 107, 157, 0.1);
                            height: 80%;
                            display: flex;
                            flex-direction: column;
                            justify-content: center;
                            align-items: center;
                            text-align: center;
                            transition: transform 0.3s ease;
                        "
                        onmouseover="this.style.transform='scale(1.02)'"
                        onmouseout="this.style.transform='scale(1)'"
                        >
                            <div style="
                                font-size: 2.5rem;
                                margin-bottom: 10px;
                            ">
                            </div>
                            <h3 style="
                                color: #ff6b9d;
                                font-size: 1.1rem;
                                font-weight: 600;
                                margin: 0 0 5px 0;
                                letter-spacing: 0.5px;
                            ">
                                With an occurrence of
                            </h3>
                            <div style="
                                font-size: 2.1rem;
                                font-weight: 800;
                                color: #ff6b9d;
                            ">
                                {max_count}
                            </div>
                            <div style="
                                font-size: 1rem;
                                color: #7f8c8d;
                                margin-top: 5px;
                            ">
                            </div>
                        </div>
                        <style>
                            @keyframes pulse {{
                                0% {{ transform: scale(1); }}
                                50% {{ transform: scale(1.05); }}
                                100% {{ transform: scale(1); }}
                            }}
                        </style>
                    """, unsafe_allow_html=True)
                
            except Exception as e:
                st.error(f"Error in analysis: {str(e)}")
        


    # 2. Continuous Univariate Analysis
    # 2. Continuous Univariate Analysis
    with st.expander("2. Univariate Analysis on Continuous Columns", expanded=True):
        st.markdown("""
            <div style="background: rgba(108, 99, 255, 0.1); padding: 10px;  margin-bottom: 50px;">
                <span style="color: #6c63ff; font-weight: 400;"> Analyze the distribution of numerical variables</span>
            </div>
        """, unsafe_allow_html=True)
        
        list_cont = ndf.select_dtypes(include="number").columns
        
        if len(list_cont) > 0:
            col1, col2 = st.columns([3, 1])
            with col1:
                selected_cont = st.selectbox(
                    "Select a continuous column:",
                    options=list_cont,
                    index=None,
                    key="cont_select"
                )
            with col2:
                outlier_reduction = st.checkbox(
                    "Outlier Reduction",
                    value=False,
                    key="outlier_reduction"
                )
            
            if selected_cont:
                try:
                    from EDA import univariate_analysis_continuous
                    with st.spinner(f"Analyzing {selected_cont}..."):
                        fig, report = univariate_analysis_continuous(ndf, selected_cont, outlier_reduction)
                    
                    # Display the chart
                    st.plotly_chart(fig, use_container_width=True)
                    
                    # Parse the report to extract values
                    stats = {}
                    outliers = 0
                    skewness = ""
                    kurtosis = ""
                    
                    for line in report:
                        if "count :" in line:
                            stats['count'] = float(line.split(":")[1].strip())
                        elif "mean :" in line:
                            stats['mean'] = float(line.split(":")[1].strip())
                        elif "std :" in line:
                            stats['std'] = float(line.split(":")[1].strip())
                        elif "min :" in line:
                            stats['min'] = float(line.split(":")[1].strip())
                        elif "25%" in line:
                            stats['q1'] = float(line.split(":")[1].strip())
                        elif "50%" in line:
                            stats['median'] = float(line.split(":")[1].strip())
                        elif "75%" in line:
                            stats['q3'] = float(line.split(":")[1].strip())
                        elif "max :" in line:
                            stats['max'] = float(line.split(":")[1].strip())
                        elif "There are" in line and "outliers" in line:
                            outliers = int(line.split("There are")[1].split("outliers")[0].strip())
                        elif "Skewness -" in line:
                            # Get the next line for skewness description
                            idx = report.index(line)
                            if idx + 1 < len(report):
                                skewness = report[idx + 1]
                        elif "Kurtosis -" in line:
                            idx = report.index(line)
                            if idx + 1 < len(report):
                                kurtosis = report[idx + 1]
                    
                    # Create 4 columns for glass boxes
                    col1, col2, col3, col4 = st.columns(4)
                    
                    # Glass Box 1: Count, Mean, Std
                    with col1:
                        st.markdown(f"""
                            <div style="
                                background: linear-gradient(135deg, rgba(108, 99, 255, 0.1), rgba(108, 99, 255, 0.05));
                                backdrop-filter: blur(10px);
                                -webkit-backdrop-filter: blur(10px);
                                border: 1px solid rgba(108, 99, 255, 0.2);
                                border-radius: 15px;
                                padding: 55px 15px;
                                box-shadow: 0 8px 32px rgba(108, 99, 255, 0.1);
                                height: 100%;
                                transition: transform 0.3s ease;
                            "
                            onmouseover="this.style.transform='scale(1.03)'"
                            onmouseout="this.style.transform='scale(1)'"
                            >
                                <div style="text-align: center; margin-bottom: 12px;">
                                    <span style="font-size: 1.8rem;"></span>
                                </div>
                                <div style="
                                    color: #6c63ff;
                                    font-size: 0.75rem;
                                    font-weight: 600;
                                    text-transform: uppercase;
                                    letter-spacing: 1px;
                                    text-align: center;
                                    margin-bottom: 10px;
                                ">
                                    Basic Statistics
                                </div>
                                <div style="
                                    display: grid;
                                    grid-template-columns: 1fr 1fr 1fr;
                                    gap: 8px;
                                    text-align: center;
                                ">
                                    <div>
                                        <div style="font-size: 0.8rem; color: #7f8c8d;">Count</div>
                                        <div style="font-size: 1.1rem; font-weight: 700; color: #7f8c8d;">{stats.get('count', 'N/A'):,.0f}</div>
                                    </div>
                                    <div>
                                        <div style="font-size: 0.8rem; color: #7f8c8d;">Mean</div>
                                        <div style="font-size: 1.1rem; font-weight: 700; color: #7f8c8d;">{stats.get('mean', 'N/A'):,.2f}</div>
                                    </div>
                                    <div>
                                        <div style="font-size: 0.8rem; color: #7f8c8d;">Std Dev</div>
                                        <div style="font-size: 1.1rem; font-weight: 700; color: #7f8c8d;">{stats.get('std', 'N/A'):,.2f}</div>
                                    </div>
                                </div>
                            </div>
                        """, unsafe_allow_html=True)
                    
                    # Glass Box 2: Percentiles (25%, 50%, 75%)
                    with col2:
                        st.markdown(f"""
                            <div style="
                                background: linear-gradient(135deg, rgba(255, 107, 157, 0.1), rgba(255, 107, 157, 0.05));
                                backdrop-filter: blur(10px);
                                -webkit-backdrop-filter: blur(10px);
                                border: 1px solid rgba(255, 107, 157, 0.2);
                                border-radius: 15px;
                                padding: 55px 15px;
                                box-shadow: 0 8px 32px rgba(255, 107, 157, 0.1);
                                height: 100%;
                                transition: transform 0.3s ease;
                            "
                            onmouseover="this.style.transform='scale(1.03)'"
                            onmouseout="this.style.transform='scale(1)'"
                            >
                                <div style="text-align: center; margin-bottom: 12px;">
                                    <span style="font-size: 1.8rem;"></span>
                                </div>
                                <div style="
                                    color: #ff6b9d;
                                    font-size: 0.75rem;
                                    font-weight: 600;
                                    text-transform: uppercase;
                                    letter-spacing: 1px;
                                    text-align: center;
                                    margin-bottom: 10px;
                                ">
                                    Percentiles
                                </div>
                                <div style="
                                    display: grid;
                                    grid-template-columns: 1fr 1fr 1fr;
                                    gap: 8px;
                                    text-align: center;
                                ">
                                    <div>
                                        <div style="font-size: 0.8rem; color: #7f8c8d;">25%</div>
                                        <div style="font-size: 1.1rem; font-weight: 700; color: #7f8c8d;">{stats.get('q1', 'N/A'):,.2f}</div>
                                    </div>
                                    <div>
                                        <div style="font-size: 0.8rem; color: #7f8c8d;">50%</div>
                                        <div style="font-size: 1.1rem; font-weight: 700; color: #7f8c8d;">{stats.get('median', 'N/A'):,.2f}</div>
                                    </div>
                                    <div>
                                        <div style="font-size: 0.8rem; color: #7f8c8d;">75%</div>
                                        <div style="font-size: 1.1rem; font-weight: 700; color: #7f8c8d;">{stats.get('q3', 'N/A'):,.2f}</div>
                                    </div>
                                </div>
                            </div>
                        """, unsafe_allow_html=True)
                    
                    # Glass Box 3: Min, Max, Outliers
                    with col3:
                        st.markdown(f"""
                            <div style="
                                background: linear-gradient(135deg, rgba(52, 211, 153, 0.1), rgba(52, 211, 153, 0.05));
                                backdrop-filter: blur(10px);
                                -webkit-backdrop-filter: blur(10px);
                                border: 1px solid rgba(52, 211, 153, 0.2);
                                border-radius: 15px;
                                padding: 20px 15px;
                                box-shadow: 0 8px 32px rgba(52, 211, 153, 0.1);
                                height: 100%;
                                transition: transform 0.3s ease;
                            "
                            onmouseover="this.style.transform='scale(1.03)'"
                            onmouseout="this.style.transform='scale(1)'"
                            >
                                <div style="text-align: center; margin-bottom: 12px;">
                                    <span style="font-size: 1.8rem;"></span>
                                </div>
                                <div style="
                                    color: #34d399;
                                    font-size: 0.75rem;
                                    font-weight: 600;
                                    text-transform: uppercase;
                                    letter-spacing: 1px;
                                    text-align: center;
                                    margin-bottom: 10px;
                                ">
                                    Range & Outliers
                                </div>
                                <div style="
                                    display: grid;
                                    grid-template-columns: 1fr 1fr;
                                    gap: 8px;
                                    text-align: center;
                                ">
                                    <div>
                                        <div style="font-size: 0.8rem; color: #7f8c8d;">Min</div>
                                        <div style="font-size: 1.1rem; font-weight: 700; color: #7f8c8d;">{stats.get('min', 'N/A'):,.2f}</div>
                                    </div>
                                    <div>
                                        <div style="font-size: 0.8rem; color: #7f8c8d;">Max</div>
                                        <div style="font-size: 1.1rem; font-weight: 700; color: #7f8c8d;">{stats.get('max', 'N/A'):,.2f}</div>
                                    </div>
                                </div>
                                <div style="
                                    margin-top: 12px;
                                    padding: 8px;
                                    background: {'rgba(239, 68, 68, 0.1)' if outliers > 0 else 'rgba(52, 211, 153, 0.1)'};
                                    border-radius: 8px;
                                    text-align: center;
                                ">
                                    <div style="font-size: 0.8rem; color: #7f8c8d;">Outliers</div>
                                    <div style="
                                        font-size: 1.1rem; 
                                        font-weight: 700; 
                                        color: {'#ef4444' if outliers > 0 else '#34d399'};
                                    ">
                                        {outliers}
                                    </div>
                                </div>
                            </div>
                        """, unsafe_allow_html=True)
                    
                    # Glass Box 4: Skewness & Kurtosis
                    with col4:
                        # Determine colors based on skewness
                        skew_color = "#6c63ff"  # default
                        if "Right Skewed" in skewness:
                            skew_color = "#f59e0b"
                        elif "Left Skewed" in skewness:
                            skew_color = "#3b82f6"
                        elif "Normally Distributed" in skewness:
                            skew_color = "#34d399"
                        
                        # Determine colors based on kurtosis
                        kurt_color = "#6c63ff"  # default
                        if "Leptokurtic" in kurtosis:
                            kurt_color = "#ef4444"
                        elif "Platykurtic" in kurtosis:
                            kurt_color = "#8b5cf6"
                        elif "Mesokurtic" in kurtosis:
                            kurt_color = "#34d399"
                        
                        st.markdown(f"""
                            <div style="
                                background: linear-gradient(135deg, rgba(139, 92, 246, 0.1), rgba(139, 92, 246, 0.05));
                                backdrop-filter: blur(10px);
                                -webkit-backdrop-filter: blur(10px);
                                border: 1px solid rgba(139, 92, 246, 0.2);
                                border-radius: 15px;
                                padding: 14px 15px;
                                box-shadow: 0 8px 32px rgba(139, 92, 246, 0.1);
                                height: 100%;
                                transition: transform 0.3s ease;
                            "
                            onmouseover="this.style.transform='scale(1.03)'"
                            onmouseout="this.style.transform='scale(1)'"
                            >
                                <div style="text-align: center; margin-bottom: 12px;">
                                    <span style="font-size: 1.8rem;"></span>
                                </div>
                                <div style="
                                    color: #8b5cf6;
                                    font-size: 0.75rem;
                                    font-weight: 600;
                                    text-transform: uppercase;
                                    letter-spacing: 1px;
                                    text-align: center;
                                    margin-bottom: 10px;
                                ">
                                    Distribution Shape
                                </div>
                                <div style="
                                    display: grid;
                                    grid-template-columns: 1fr;
                                    gap: 10px;
                                ">
                                    <div style="
                                        padding: 8px;
                                        background: rgba(139, 92, 246, 0.05);
                                        border-radius: 8px;
                                        text-align: center;
                                    ">
                                        <div style="font-size: 0.8rem; color: #7f8c8d;">Skewness</div>
                                        <div style="
                                            font-size: 0.85rem; 
                                            font-weight: 600; 
                                            color: {skew_color};
                                            margin-top: 3px;
                                        ">
                                            {skewness if skewness else 'N/A'}
                                        </div>
                                    </div>
                                    <div style="
                                        padding: 8px;
                                        background: rgba(139, 92, 246, 0.05);
                                        border-radius: 8px;
                                        text-align: center;
                                    ">
                                        <div style="font-size: 0.8rem; color: #7f8c8d;">Kurtosis</div>
                                        <div style="
                                            font-size: 0.85rem; 
                                            font-weight: 600; 
                                            color: {kurt_color};
                                            margin-top: 3px;
                                        ">
                                            {kurtosis if kurtosis else 'N/A'}
                                        </div>
                                    </div>
                                </div>
                            </div>
                        """, unsafe_allow_html=True)

                except Exception as e:
                    st.error(f"Error in analysis: {str(e)}")
        else:
            st.info("No continuous columns found in the dataset")   
    # 3. Bivariate Analysis - Categorical & Continuous
    # 3. Bivariate Analysis - Categorical & Continuous
    with st.expander("3. Bivariate Analysis - Categorical & Continuous", expanded=True):
        st.markdown("""
            <div style="background: rgba(108, 99, 255, 0.1); padding: 10px;  margin-bottom: 50px;">
                <span style="color: #6c63ff; font-weight: 400;"> Analyze the distribution of numerical variables</span>
            </div>
        """, unsafe_allow_html=True)
        
        list_cat = ndf.select_dtypes(include="object").columns.astype("string")
        list_cont = ndf.select_dtypes(include="number").columns
        
        if len(list_cat) > 0 and len(list_cont) > 0:
            col1, col2, col3, col4, col5 = st.columns([1, 1, 1, 1, 1])
            with col1:
                n = st.number_input(
                    "Number of top categories:",
                    min_value=1,
                    max_value=50,
                    value=10,
                    step=1,
                    key="biv_cat_n"
                )
            with col2:
                selected_cat = st.selectbox(
                    "Select categorical column:",
                    options=list_cat,
                    index=None,
                    key="biv_cat_select"
                )
            with col3:
                selected_cont = st.selectbox(
                    "Select continuous column:",
                    options=list_cont,
                    index=None,
                    key="biv_cont_select"
                )
            with col4:
                outlier_reduction = st.checkbox(
                    "Outlier Reduction",
                    value=False,
                    key="biv_outlier_reduction"
                )
            
            if selected_cat and selected_cont and n > 0:
                try:
                    from EDA import Biavriate_analysis_categorical_numerical
                    with st.spinner(f"Analyzing {selected_cat} vs {selected_cont}..."):
                        fig, report = Biavriate_analysis_categorical_numerical(ndf, selected_cat, selected_cont, n, outlier_reduction)
                    
                    st.plotly_chart(fig, use_container_width=True)
                    
                    # Parse the report to extract values
                    top_cat = ""
                    top_num = 0.0
                    test_type = ""
                    t_stat = 0.0
                    p_value = 0.0
                    conclusion = ""
                    
                    for line in report:
                        if "The top" in line and "is :" in line:
                            top_cat = line.split("is :")[1].strip()
                        elif "with" in line and "of :" in line:
                            top_num = float(line.split("of :")[1].strip())
                        elif "Hypothesis testing -" in line:
                            test_type = line.replace("Hypothesis testing -", "").strip()
                        elif "Test statistic :" in line:
                            t_stat = float(line.split(":")[1].strip())
                        elif "P-value :" in line:
                            p_value = float(line.split(":")[1].strip())
                        elif "Reject H0:" in line:
                            conclusion = line.replace("Reject H0:", "").strip()
                        elif "Fail to reject H0:" in line:
                            conclusion = line.replace("Fail to reject H0:", "").strip()
                    
                    # Create 4 columns for glass boxes
                    col1, col2, col3, col4 = st.columns(4)
                    
                    # Glass Box 1: Top Category (with animation)
                    with col1:
                        st.markdown(f"""
                            <div style="
                                background: linear-gradient(135deg, rgba(108, 99, 255, 0.1), rgba(108, 99, 255, 0.05));
                                backdrop-filter: blur(10px);
                                -webkit-backdrop-filter: blur(10px);
                                border: 1px solid rgba(108, 99, 255, 0.2);
                                border-radius: 15px;
                                padding: 58px 15px;
                                box-shadow: 0 8px 32px rgba(108, 99, 255, 0.1);
                                min-height: 180px;
                                height: 100%;
                                transition: transform 0.3s ease;
                                display: flex;
                                flex-direction: column;
                                justify-content: center;
                                align-items: center;
                                text-align: center;
                            "
                            onmouseover="this.style.transform='scale(1.03)'"
                            onmouseout="this.style.transform='scale(1)'"
                            >
                                <div style="font-size: 2.2rem; margin-bottom: 10px;"></div>
                                <div style="
                                    color: #6c63ff;
                                    font-size: 0.85rem;
                                    font-weight: 600;
                                    text-transform: uppercase;
                                    letter-spacing: 1px;
                                    margin-bottom: 8px;
                                ">
                                    Top {selected_cat}
                                </div>
                                <div style="
                                    font-size: 1.6rem;
                                    font-weight: 800;
                                    color: #2c3e50;
                                    background: linear-gradient(135deg, #6c63ff, #a78bfa);
                                    -webkit-background-clip: text;
                                    -webkit-text-fill-color: transparent;
                                    background-clip: text;
                                    animation: pulse 2s infinite;
                                ">
                                    {top_cat if top_cat else 'N/A'}
                                </div>
                            </div>
                            <style>
                                @keyframes pulse {{
                                    0% {{ transform: scale(1); }}
                                    50% {{ transform: scale(1.05); }}
                                    100% {{ transform: scale(1); }}
                                }}
                            </style>
                        """, unsafe_allow_html=True)
                    
                    # Glass Box 2: Top Value
                    with col2:
                        st.markdown(f"""
                            <div style="
                                background: linear-gradient(135deg, rgba(255, 107, 157, 0.1), rgba(255, 107, 157, 0.05));
                                backdrop-filter: blur(10px);
                                -webkit-backdrop-filter: blur(10px);
                                border: 1px solid rgba(255, 107, 157, 0.2);
                                border-radius: 15px;
                                padding: 51px 15px;
                                box-shadow: 0 8px 32px rgba(255, 107, 157, 0.1);
                                min-height: 180px;
                                height: 100%;
                                transition: transform 0.3s ease;
                                display: flex;
                                flex-direction: column;
                                justify-content: center;
                                align-items: center;
                                text-align: center;
                            "
                            onmouseover="this.style.transform='scale(1.03)'"
                            onmouseout="this.style.transform='scale(1)'"
                            >
                                <div style="font-size: 2.2rem; margin-bottom: 10px;"></div>
                                <div style="
                                    color: #ff6b9d;
                                    font-size: 0.85rem;
                                    font-weight: 600;
                                    text-transform: uppercase;
                                    letter-spacing: 1px;
                                    margin-bottom: 8px;
                                ">
                                    with {selected_cont}
                                </div>
                                <div style="
                                    font-size: 2.2rem;
                                    font-weight: 800;
                                    color: #ff6b9d;
                                ">
                                    {top_num:.2f}
                                </div>
                            </div>
                        """, unsafe_allow_html=True)
                    
                    # Glass Box 3: Hypothesis Test Results (Greenish)
                    with col3:
                        # Determine color based on test type
                        if "ANOVA" in test_type:
                            test_color = "#059669"
                            bg_color = "rgba(5, 150, 105, 0.1)"
                            border_color = "rgba(5, 150, 105, 0.2)"
                            shadow_color = "rgba(5, 150, 105, 0.1)"
                        else:
                            test_color = "#059669"
                            bg_color = "rgba(5, 150, 105, 0.1)"
                            border_color = "rgba(5, 150, 105, 0.2)"
                            shadow_color = "rgba(5, 150, 105, 0.1)"
                        
                        st.markdown(f"""
                            <div style="
                                background: linear-gradient(135deg, {bg_color}, {bg_color.replace('0.1', '0.05')});
                                backdrop-filter: blur(10px);
                                -webkit-backdrop-filter: blur(10px);
                                border: 1px solid {border_color};
                                border-radius: 15px;
                                padding: 41px 15px;
                                box-shadow: 0 8px 32px {shadow_color};
                                min-height: 180px;
                                height: 100%;
                                transition: transform 0.3s ease;
                            "
                            onmouseover="this.style.transform='scale(1.03)'"
                            onmouseout="this.style.transform='scale(1)'"
                            >
                                <div style="text-align: center; margin-bottom: 12px;">
                                    <span style="font-size: 2.2rem;"></span>
                                </div>
                                <div style="
                                    color: {test_color};
                                    font-size: 0.85rem;
                                    font-weight: 700;
                                    text-transform: uppercase;
                                    letter-spacing: 1px;
                                    text-align: center;
                                    margin-bottom: 12px;
                                ">
                                    {test_type if test_type else 'Hypothesis Test'}
                                </div>
                                <div style="
                                    display: grid;
                                    grid-template-columns: 1fr 1fr;
                                    gap: 8px;
                                    text-align: center;
                                ">
                                    <div style="
                                        background: rgba(0,0,0,0.03);
                                        padding: 8px;
                                        border-radius: 8px;
                                    ">
                                        <div style="font-size: 1rem; color: #7f8c8d;">Test Statistic</div>
                                        <div style="font-size: 1.1rem; font-weight: 700; color:  {test_color};">{t_stat:.4f}</div>
                                    </div>
                                    <div style="
                                        background: rgba(0,0,0,0.03);
                                        padding: 8px;
                                        border-radius: 8px;
                                    ">
                                        <div style="font-size: 1rem; color: #7f8c8d;">P-Value</div>
                                        <div style="font-size: 1.1rem; font-weight: 700; color: {'#ef4444' if p_value < 0.05 else '#059669'};">
                                            {p_value:.4f}
                                        </div>
                                    </div>
                                </div>
                            </div>
                        """, unsafe_allow_html=True)
                    
                    # Glass Box 4: Conclusion (Bluish-Purple)
                    with col4:
                        # Determine color based on conclusion
                        if "significant influence" in conclusion:
                            if "no significant" in conclusion:
                                conclusion_color = "#4f46e5"
                                conclusion_bg = "rgba(79, 70, 229, 0.1)"
                                conclusion_border = "rgba(79, 70, 229, 0.2)"
                                status_text = "No Significant Influence"
                            else:
                                conclusion_color = "#7c3aed"
                                conclusion_bg = "rgba(124, 58, 237, 0.1)"
                                conclusion_border = "rgba(124, 58, 237, 0.2)"
                                status_text = "Significant Influence"
                        else:
                            conclusion_color = "#4f46e5"
                            conclusion_bg = "rgba(79, 70, 229, 0.1)"
                            conclusion_border = "rgba(79, 70, 229, 0.2)"
                            status_text = "Analysis Complete"
                        
                        st.markdown(f"""
                            <div style="
                                background: linear-gradient(135deg, {conclusion_bg}, {conclusion_bg.replace('0.1', '0.05')});
                                backdrop-filter: blur(10px);
                                -webkit-backdrop-filter: blur(10px);
                                border: 1px solid {conclusion_border};
                                border-radius: 15px;
                                padding: 40px 15px;
                                box-shadow: 0 8px 32px {conclusion_border.replace('0.2', '0.1')};
                                min-height: 180px;
                                height: 100%;
                                transition: transform 0.3s ease;
                                display: flex;
                                flex-direction: column;
                                justify-content: center;
                            "
                            onmouseover="this.style.transform='scale(1.03)'"
                            onmouseout="this.style.transform='scale(1)'"
                            >
                                <div style="text-align: center; margin-bottom: 10px;">
                                    <span style="font-size: 2.5rem;"></span>
                                </div>
                                <div style="
                                    color: {conclusion_color};
                                    font-size: 0.9rem;
                                    font-weight: 700;
                                    text-transform: uppercase;
                                    letter-spacing: 1px;
                                    text-align: center;
                                    margin-bottom: 8px;
                                ">
                                    {status_text}
                                </div>
                                <div style="
                                    font-size: 1.1rem;
                                    font-weight: 600;
                                    color: #7f8c8d;
                                    text-align: center;
                                    padding: 8px;
                                    background: rgba(0,0,0,0.03);
                                    border-radius: 8px;
                                    margin-top: 5px;
                                ">
                                    {conclusion if conclusion else 'Analysis complete'}
                                </div>
                            </div>
                        """, unsafe_allow_html=True)
                        
                except Exception as e:
                    st.error(f"Error in analysis: {str(e)}")
        else:
            if len(list_cat) == 0:
                st.info("No categorical columns found for bivariate analysis")
            if len(list_cont) == 0:
                st.info("No continuous columns found for bivariate analysis")
    # 4. Correlation Matrix
    # 4. Correlation Matrix
    with st.expander("4. Correlation Matrix", expanded=True):

        st.markdown("""
            <div style="
                background: rgba(108, 99, 255, 0.1);
                padding: 10px;
                margin-bottom: 50px;
            ">
            <span style="
                color: #6c63ff;
                font-weight: 400;
            ">
                Visualize correlation between continuous columns 
            </span>
            </div>
        """, unsafe_allow_html=True)

        list_cont = ndf.select_dtypes(include="number").columns

        try:
            from EDA import corr_cont

            # Create columns for button and checkbox
            col_btn, col_check = st.columns([3, 1])
            
            with col_btn:
                corr_button = st.button(
                    "Generate Correlation Matrix",
                    key="corr_btn"
                )
            
            with col_check:
                outlier_reduction = st.checkbox(
                    "Outlier Reduction",
                    value=False,
                    key="corr_outlier_reduction"
                )

            if corr_button:

                with st.spinner("Calculating correlations..."):

                    fig, report = corr_cont(ndf, outlier_reduction)

                    st.plotly_chart(
                        fig,
                        use_container_width=True,
                        key="corr_heatmap"
                    )

                # Extract correlations from report
                positive_correlations = []
                negative_correlations = []

                for line in report:
                    if "Strong correlations found" in line:
                        continue
                    elif "No strong correlations found" in line:
                        break
                    elif line.strip().startswith("-"):
                        try:
                            text = line.strip()[2:]
                            cols_part, rest = text.split(": ", 1)
                            corr_value = float(rest.split(" (")[0])
                            cols_part = cols_part.replace(" and ", " ↔ ")
                            
                            if "positive" in rest.lower():
                                positive_correlations.append((cols_part, corr_value))
                            elif "negative" in rest.lower():
                                negative_correlations.append((cols_part, corr_value))
                        except Exception:
                            pass

                col1, col2 = st.columns(2)

                # Positive Correlations
                with col1:

                    if positive_correlations:

                        st.markdown(f"""
                            <div style="
                                background: linear-gradient(135deg, rgba(59,130,246,0.08), rgba(59,130,246,0.03));
                                backdrop-filter: blur(10px);
                                border: 1px solid rgba(59,130,246,0.2);
                                border-radius: 15px;
                                padding: 28px 12px;
                                box-shadow: 0 8px 32px rgba(59,130,246,0.08);
                                height: 100%;
                            ">
                            <div style="display: flex; align-items: center; margin-bottom: 12px;">
                                <span style="color: #3b82f6; font-size: 1.2rem; font-weight: 700;">Positive Correlations</span>
                                <span style="margin-left: 10px; background: #3b82f6; color: white; font-size: 0.9rem; font-weight: 700; padding: 2px 12px; border-radius: 50%; min-width: 28px; text-align: center;">{len(positive_correlations)}</span>
                                <span style="margin-left: auto; background: #3b82f6; color: white; font-size: 0.7rem; padding: 2px 10px; border-radius: 12px;">r > +0.6</span>
                            </div>
                            <div style="max-height: 200px; overflow-y: auto;">
                        """, unsafe_allow_html=True)

                        # Display each correlation using st.markdown
                        for cols, corr_val in positive_correlations:
                            col1_name, col2_name = [x.strip() for x in cols.split("↔")]
                            
                            st.markdown(f"""
                                <div style="
                                    display:flex;
                                    justify-content:space-between;
                                    align-items:center;
                                    padding:6px 10px;
                                    margin-bottom:4px;
                                    background:rgba(59,130,246,0.05);
                                    border-radius:6px;
                                ">
                                <span style="font-size:1rem; color:#d1d5db;">{col1_name} ↔ {col2_name}</span>
                                <span style="font-size:1rem; font-weight:700; color:#3b82f6; background:rgba(59,130,246,0.1); padding:2px 10px; border-radius:12px;">{corr_val:.3f}</span>
                                </div>
                            """, unsafe_allow_html=True)

                        # Close the divs
                        st.markdown("""
                            </div>
                            </div>
                        """, unsafe_allow_html=True)

                    else:

                        st.markdown("""
                            <div style="
                                background:rgba(59,130,246,0.05);
                                border:1px solid rgba(59,130,246,0.2);
                                border-radius:15px;
                                padding:20px 15px;
                                text-align:center;
                                height: 100%;
                                display: flex;
                                flex-direction: column;
                                justify-content: center;
                                align-items: center;
                            ">
                            <span style="color:#3b82f6; font-size:1.2rem; font-weight:700;">Positive Correlations</span>
                            <br><br>
                            <span style="color:#d1d5db; font-size:1rem;">No strong positive correlations found</span>
                            </div>
                        """, unsafe_allow_html=True)

                # Negative Correlations
                with col2:

                    if negative_correlations:

                        st.markdown("""
                            <div style="
                                background: linear-gradient(135deg, rgba(244,63,94,0.08), rgba(244,63,94,0.03));
                                backdrop-filter: blur(10px);
                                border: 1px solid rgba(244,63,94,0.2);
                                border-radius: 15px;
                                padding: 15px 12px;
                                box-shadow: 0 8px 32px rgba(244,63,94,0.08);
                                height: 100%;
                            ">
                            <div style="display: flex; align-items: center; margin-bottom: 12px;">
                                <span style="color: #f43f5e; font-size: 1.2rem; font-weight: 700;">Negative Correlations</span>
                                <span style="margin-left: auto; background: #f43f5e; color: white; font-size: 0.7rem; padding: 2px 10px; border-radius: 12px;">r < -0.6</span>
                            </div>
                            <div style="max-height: 200px; overflow-y: auto;">
                        """, unsafe_allow_html=True)

                        # Display each correlation using st.markdown
                        for cols, corr_val in negative_correlations:
                            col1_name, col2_name = [x.strip() for x in cols.split("↔")]
                            
                            st.markdown(f"""
                                <div style="
                                    display:flex;
                                    justify-content:space-between;
                                    align-items:center;
                                    padding:6px 10px;
                                    margin-bottom:4px;
                                    background:rgba(244,63,94,0.05);
                                    border-radius:6px;
                                ">
                                <span style="font-size:1rem; color:#d1d5db;">{col1_name} ↔ {col2_name}</span>
                                <span style="font-size:1rem; font-weight:700; color:#f43f5e; background:rgba(244,63,94,0.1); padding:2px 10px; border-radius:12px;">{corr_val:.3f}</span>
                                </div>
                            """, unsafe_allow_html=True)

                        # Close the divs
                        st.markdown("""
                            </div>
                            </div>
                        """, unsafe_allow_html=True)

                    else:

                        st.markdown("""
                            <div style="
                                background:rgba(244,63,94,0.05);
                                border:1px solid rgba(244,63,94,0.2);
                                border-radius:15px;
                                padding:20px 15px;
                                text-align:center;
                                height: 100%;
                                display: flex;
                                flex-direction: column;
                                justify-content: center;
                                align-items: center;
                            ">
                            <span style="color:#f43f5e; font-size:1.2rem; font-weight:700;">Negative Correlations</span>
                            <br><br>
                            <span style="color:#d1d5db; font-size:1rem;">No strong negative correlations found</span>
                            </div>
                        """, unsafe_allow_html=True)

                

        except Exception as e:

            st.error(
                f"Error generating correlation matrix: {str(e)}"
            )

    
    # 5. Bivariate Analysis - Continuous & Continuous
    # 5. Bivariate Analysis - Continuous & Continuous
    with st.expander("5. Bivariate Analysis - Continuous & Continuous ", expanded=True):
        st.markdown("""
            <div style="
                background: rgba(108, 99, 255, 0.1);
                padding: 10px;
                margin-bottom: 50px;
            ">
            <span style="
                color: #6c63ff;
                font-weight: 400;
            ">
                Visualize correlation between continuous columns 
            </span>
            </div>
        """, unsafe_allow_html=True)
        
        list_cont = ndf.select_dtypes(include="number").columns
        
        if len(list_cont) >= 2:
            col1, col2, col3 = st.columns([2, 2, 1])
            with col1:
                selected_cont_1 = st.selectbox(
                    "Select first continuous column:",
                    options=list_cont,
                    index=None,
                    key="cont1_select"
                )
            with col2:
                selected_cont_2 = st.selectbox(
                    "Select second continuous column:",
                    options=list_cont,
                    index=None,
                    key="cont2_select"
                )
            with col3:
                st.markdown("<br>", unsafe_allow_html=True)  # Add spacing
                outlier_reduction = st.checkbox(
                    "Outlier Reduction",
                    value=False,
                    key="cont_outlier_reduction"
                )
            
            if selected_cont_1 and selected_cont_2 and selected_cont_1 != selected_cont_2:
                try:
                    from EDA import Biavriate_analysis_numerical_numerical
                    with st.spinner(f"Analyzing {selected_cont_1} vs {selected_cont_2}..."):
                        fig, report, test_stats = Biavriate_analysis_numerical_numerical(
                            ndf, selected_cont_1, selected_cont_2, outlier_reduction
                        )
                        
                        # Display the figure
                        st.plotly_chart(fig, use_container_width=True)
                        
                        # Create two columns for glass boxes
                        glass_col1, glass_col2 = st.columns(2)
                        
                        # Glass Box 1: Hypothesis Test Results (Blue)
                        with glass_col1:
                            st.markdown(f"""
                                <div style="
                                    background: linear-gradient(135deg, rgba(59,130,246,0.08), rgba(59,130,246,0.03));
                                    backdrop-filter: blur(10px);
                                    border: 1px solid rgba(59,130,246,0.2);
                                    border-radius: 15px;
                                    padding: 20px 15px;
                                    box-shadow: 0 8px 32px rgba(59,130,246,0.08);
                                    min-height: 120px;
                                    display: flex;
                                    flex-direction: column;
                                    justify-content: center;
                                ">
                                <div style="
                                    color: #3b82f6;
                                    font-size: 1.1rem;
                                    font-weight: 700;
                                    text-align: center;
                                    margin-bottom: 12px;
                                ">
                                    Pearson's Hypothesis Test
                                </div>
                                <div style="
                                    display: flex;
                                    justify-content: space-around;
                                    text-align: center;
                                ">
                                    <div>
                                        <div style="
                                            font-size: 0.8rem;
                                            color: #94a3b8;
                                        ">
                                            Test Statistic
                                        </div>
                                        <div style="
                                            font-size: 1rem;
                                            color: #d1d5db;
                                            font-weight: 600;
                                        ">
                                            {test_stats['test_statistic']:.4f}
                                        </div>
                                    </div>
                                    <div>
                                        <div style="
                                            font-size: 0.8rem;
                                            color: #94a3b8;
                                        ">
                                            P-Value
                                        </div>
                                        <div style="
                                            font-size: 1rem;
                                            color: {'#ef4444' if test_stats['p_value'] < 0.05 else '#34d399'};
                                            font-weight: 600;
                                        ">
                                            {test_stats['p_value']:.4f}
                                        </div>
                                    </div>
                                </div>
                                </div>
                            """, unsafe_allow_html=True)
                        
                        # Glass Box 2: Significance Result (Red)
                        with glass_col2:
                            significance_text = f"{selected_cont_1} has significant influence on {selected_cont_2}" if test_stats['significant'] else f"{selected_cont_1} does not have significant influence on {selected_cont_2}"
                            
                            st.markdown(f"""
                                <div style="
                                    background: linear-gradient(135deg, rgba(244,63,94,0.08), rgba(244,63,94,0.03));
                                    backdrop-filter: blur(10px);
                                    border: 1px solid rgba(244,63,94,0.2);
                                    border-radius: 15px;
                                    padding: 32.5px 15px;
                                    box-shadow: 0 8px 32px rgba(244,63,94,0.08);
                                    min-height: 120px;
                                    display: flex;
                                    flex-direction: column;
                                    justify-content: center;
                                    align-items: center;
                                    text-align: center;
                                ">
                                <div style="
                                    color: #f43f5e;
                                    font-size: 1.1rem;
                                    font-weight: 700;
                                    margin-bottom: 8px;
                                ">
                                    {'Significant Influence' if test_stats['significant'] else 'No Significant Influence'}
                                </div>
                                <div style="
                                    font-size: 1rem;
                                    color: #d1d5db;
                                ">
                                    {significance_text}
                                </div>
                                </div>
                            """, unsafe_allow_html=True)
                        
                except Exception as e:
                    st.error(f"Error in analysis: {str(e)}")
            elif selected_cont_1 and selected_cont_2 and selected_cont_1 == selected_cont_2:
                st.warning("Please select two different columns")
        else:
            st.info("Need at least 2 continuous columns for this analysis")
    



    # 6. Bivariate Analysis - Categorical & Categorical
    with st.expander("6.  Bivariate Analysis - Categorical & Categorical ", expanded=True):
        st.markdown("""
            <div style="
                background: rgba(108, 99, 255, 0.1);
                padding: 10px;
                margin-bottom: 50px;
            ">
            <span style="
                color: #6c63ff;
                font-weight: 400;
            ">
                Visualize correlation between categorical columns 
            </span>
            </div>
        """, unsafe_allow_html=True)
        
        list_cat = ndf.select_dtypes(include="object").columns.astype("string")
        
        if len(list_cat) >= 2:
            binary_cat = [col for col in list_cat if ndf[col].nunique() == 2]
            
            col1, col2 = st.columns(2)
            with col1:
                selected_cat_1 = st.selectbox(
                    "Select first categorical column:",
                    options=list_cat,
                    index=None if len(list_cat) > 0 else None,
                    key="cat1_select"
                )
            with col2:
                if binary_cat:
                    selected_cat_2 = st.selectbox(
                        "Select second categorical column (binary):",
                        options=binary_cat,
                        index=None if len(binary_cat) > 0 else None,
                        key="cat2_select"
                    )
                else:
                    st.warning("No binary categorical columns found for second selection")
                    selected_cat_2 = None
            
            if selected_cat_1 and selected_cat_2 and selected_cat_1 != selected_cat_2:
                try:
                    from EDA import Biavriate_analysis_Categorical_Categorical
                    with st.spinner(f"Analyzing {selected_cat_1} vs {selected_cat_2}..."):
                        fig, report, test_stats = Biavriate_analysis_Categorical_Categorical(ndf, selected_cat_1, selected_cat_2)
                    
                    st.plotly_chart(fig, use_container_width=True)
                    
                    # Create two columns for glass boxes
                    glass_col1, glass_col2 = st.columns(2)
                    
                    # Glass Box 1: Hypothesis Test Results (Blue)
                    with glass_col1:
                        st.markdown(f"""
                            <div style="
                                background: linear-gradient(135deg, rgba(59,130,246,0.08), rgba(59,130,246,0.03));
                                backdrop-filter: blur(10px);
                                border: 1px solid rgba(59,130,246,0.2);
                                border-radius: 15px;
                                padding: 20px 15px;
                                box-shadow: 0 8px 32px rgba(59,130,246,0.08);
                                min-height: 120px;
                                display: flex;
                                flex-direction: column;
                                justify-content: center;
                            ">
                            <div style="
                                color: #3b82f6;
                                font-size: 1.1rem;
                                font-weight: 700;
                                text-align: center;
                                margin-bottom: 12px;
                            ">
                                Chi-square Test for Independence
                            </div>
                            <div style="
                                display: flex;
                                justify-content: space-around;
                                text-align: center;
                            ">
                                <div>
                                    <div style="
                                        font-size: 0.8rem;
                                        color: #94a3b8;
                                    ">
                                        Test Statistic
                                    </div>
                                    <div style="
                                        font-size: 1rem;
                                        color: #d1d5db;
                                        font-weight: 600;
                                    ">
                                        {test_stats['test_statistic']:.4f}
                                    </div>
                                </div>
                                <div>
                                    <div style="
                                        font-size: 0.8rem;
                                        color: #94a3b8;
                                    ">
                                        P-Value
                                    </div>
                                    <div style="
                                        font-size: 1rem;
                                        color: {'#ef4444' if test_stats['p_value'] < 0.05 else '#34d399'};
                                        font-weight: 600;
                                    ">
                                        {test_stats['p_value']:.4f}
                                    </div>
                                </div>
                            </div>
                            </div>
                        """, unsafe_allow_html=True)
                    
                    # Glass Box 2: Significance Result (Red)
                    with glass_col2:
                        significance_text = f"{selected_cat_1} has significant influence on {selected_cat_2}" if test_stats['significant'] else f"{selected_cat_1} does not have significant influence on {selected_cat_2}"
                        
                        st.markdown(f"""
                            <div style="
                                background: linear-gradient(135deg, rgba(244,63,94,0.08), rgba(244,63,94,0.03));
                                backdrop-filter: blur(10px);
                                border: 1px solid rgba(244,63,94,0.2);
                                border-radius: 15px;
                                padding: 32.5px 15px;
                                box-shadow: 0 8px 32px rgba(244,63,94,0.08);
                                min-height: 120px;
                                display: flex;
                                flex-direction: column;
                                justify-content: center;
                                align-items: center;
                                text-align: center;
                            ">
                            <div style="
                                color: #f43f5e;
                                font-size: 1.1rem;
                                font-weight: 700;
                                margin-bottom: 8px;
                            ">
                                {'Significant Influence' if test_stats['significant'] else 'No Significant Influence'}
                            </div>
                            <div style="
                                font-size: 1rem;
                                color: #d1d5db;
                            ">
                                {significance_text}
                            </div>
                            </div>
                        """, unsafe_allow_html=True)
                    
                except Exception as e:
                    st.error(f"Error in analysis: {str(e)}")
            elif selected_cat_1 and selected_cat_2 and selected_cat_1 == selected_cat_2:
                st.warning("Please select two different categorical columns")
        else:
            st.info("Need at least 2 categorical columns for this analysis")








    # Final success message
    st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(108,99,255,0.1), rgba(255,107,157,0.1)); 
                    border-radius: 20px; padding: 30px; text-align: center; margin: 30px 0; 
                    border: 1px solid rgba(108,99,255,0.2);">
            <h3 style="margin-bottom: 10px;">🎉 Analysis Complete</h3>
            <p style="color: #8892b0;">All analyses have been completed successfully</p>
        </div>
    """, unsafe_allow_html=True)

else:
    st.markdown("""
        <div style="text-align: center; padding: 60px 20px;">
            <div style="font-size: 48px; margin-bottom: 20px;">📱</div>
            <h2 style="margin-bottom: 10px;">Ready to Analyze Your Data</h2>
            <p style="color: #8892b0; font-size: 16px; max-width: 500px; margin: 0 auto;">
                Upload your smartphone data CSV file to begin the intelligent processing pipeline.
                We'll clean, restructure, impute missing values and analyze data automatically.
            </p>
            <div style="margin-top: 30px;">
                <span class="status-badge status-success">● Ready for upload</span>
            </div>
        </div>
    """, unsafe_allow_html=True)

st.markdown("""
    <div style="text-align: center; padding: 30px 0 10px 0; border-top: 1px solid rgba(255,255,255,0.05); margin-top: 40px;">
        <p style="color: #5a6378; font-size: 12px;">
            Built with Streamlit • 📱 Smartphone Data Analytics v2.0
        </p>
    </div>
""", unsafe_allow_html=True)