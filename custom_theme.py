import streamlit as st

def apply_custom_theme():
    """Apply custom CSS theme to make the website beautiful"""
    
    custom_css = """
    <style>
    /* Main theme colors */
    :root {
        --primary-color: #1f77b4;
        --secondary-color: #ff7f0e;
        --success-color: #2ca02c;
        --warning-color: #ff7f0e;
        --danger-color: #d62728;
        --info-color: #17a2b8;
        --light-color: #f8f9fa;
        --dark-color: #343a40;
        --background-color: #f5f5f5;
        --card-background: #ffffff;
        --text-color: #333333;
        --border-color: #dee2e6;
    }
    
    /* Global styles */
    .main .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 1200px;
    }
    
    /* Sidebar styling */
    .css-1d391kg {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
    }
    
    .css-1d391kg .sidebar-content {
        background: transparent;
    }
    
    .css-1d391kg .sidebar-content .sidebar-title {
        color: white;
        font-weight: bold;
        font-size: 1.5rem;
        text-align: center;
        margin-bottom: 2rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    }
    
    .css-1d391kg .sidebar-content .stRadio > label {
        color: white;
        font-weight: 500;
        padding: 0.5rem;
        border-radius: 8px;
        margin: 0.2rem 0;
        transition: all 0.3s ease;
    }
    
    .css-1d391kg .sidebar-content .stRadio > label:hover {
        background-color: rgba(255,255,255,0.1);
        transform: translateX(5px);
    }
    
    .css-1d391kg .sidebar-content .stRadio > label > div[data-testid="stMarkdownContainer"] {
        color: white;
    }
    
    /* Main content area */
    .main .block-container {
        background: var(--background-color);
        border-radius: 15px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        padding: 2rem;
        margin: 1rem;
    }
    
    /* Headers */
    h1 {
        color: var(--primary-color);
        font-weight: bold;
        text-align: center;
        margin-bottom: 2rem;
        text-shadow: 1px 1px 2px rgba(0,0,0,0.1);
    }
    
    h2 {
        color: var(--primary-color);
        font-weight: 600;
        margin-top: 2rem;
        margin-bottom: 1rem;
        border-bottom: 2px solid var(--primary-color);
        padding-bottom: 0.5rem;
    }
    
    h3 {
        color: var(--dark-color);
        font-weight: 600;
        margin-top: 1.5rem;
        margin-bottom: 1rem;
    }
    
    /* Text areas and input fields */
    .stTextArea > div > div > textarea,
    .stTextInput > div > div > input,
    .stSelectbox > div > div > select {
        background-color: #f8f9fa !important;
        border: 2px solid #e9ecef !important;
        border-radius: 10px !important;
        padding: 12px !important;
        font-size: 14px !important;
        transition: all 0.3s ease !important;
        box-shadow: inset 0 2px 4px rgba(0,0,0,0.1) !important;
    }
    
    .stTextArea > div > div > textarea:focus,
    .stTextInput > div > div > input:focus,
    .stSelectbox > div > div > select:focus {
        border-color: var(--primary-color) !important;
        box-shadow: 0 0 0 3px rgba(31, 119, 180, 0.1) !important;
        outline: none !important;
    }
    
    /* File uploader */
    .stFileUploader > div {
        background-color: #f8f9fa !important;
        border: 2px dashed #dee2e6 !important;
        border-radius: 10px !important;
        padding: 20px !important;
        text-align: center !important;
        transition: all 0.3s ease !important;
    }
    
    .stFileUploader > div:hover {
        border-color: var(--primary-color) !important;
        background-color: rgba(31, 119, 180, 0.05) !important;
    }
    
    /* Buttons */
    .stButton > button {
        background: linear-gradient(135deg, var(--primary-color) 0%, #5a67d8 100%);
        color: white;
        border: none;
        border-radius: 25px;
        padding: 0.5rem 2rem;
        font-weight: 600;
        font-size: 14px;
        transition: all 0.3s ease;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 12px rgba(0, 0, 0, 0.15);
        background: linear-gradient(135deg, #5a67d8 0%, var(--primary-color) 100%);
    }
    
    /* Primary buttons */
    .stButton > button[kind="primary"] {
        background: linear-gradient(135deg, #ff6b6b 0%, #ee5a24 100%);
        box-shadow: 0 4px 6px rgba(255, 107, 107, 0.3);
    }
    
    .stButton > button[kind="primary"]:hover {
        background: linear-gradient(135deg, #ee5a24 0%, #ff6b6b 100%);
        box-shadow: 0 6px 12px rgba(255, 107, 107, 0.4);
    }
    
    /* Secondary buttons */
    .stButton > button[kind="secondary"] {
        background: linear-gradient(135deg, #6c757d 0%, #495057 100%);
        box-shadow: 0 4px 6px rgba(108, 117, 125, 0.3);
    }
    
    .stButton > button[kind="secondary"]:hover {
        background: linear-gradient(135deg, #495057 0%, #6c757d 100%);
        box-shadow: 0 6px 12px rgba(108, 117, 125, 0.4);
    }
    
    /* Cards and containers */
    .stAlert {
        border-radius: 10px;
        border: none;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
        margin: 1rem 0;
    }
    
    .stSuccess {
        background: linear-gradient(135deg, #d4edda 0%, #c3e6cb 100%);
        border-left: 4px solid var(--success-color);
    }
    
    .stWarning {
        background: linear-gradient(135deg, #fff3cd 0%, #ffeaa7 100%);
        border-left: 4px solid var(--warning-color);
    }
    
    .stError {
        background: linear-gradient(135deg, #f8d7da 0%, #f5c6cb 100%);
        border-left: 4px solid var(--danger-color);
    }
    
    .stInfo {
        background: linear-gradient(135deg, #d1ecf1 0%, #bee5eb 100%);
        border-left: 4px solid var(--info-color);
    }
    
    /* Metrics */
    .metric-container {
        background: white;
        padding: 1.5rem;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
        margin: 0.5rem;
        text-align: center;
        border: 1px solid #e9ecef;
    }
    
    /* Progress bars */
    .stProgress > div > div > div {
        background: linear-gradient(90deg, var(--primary-color) 0%, #5a67d8 100%);
        border-radius: 10px;
    }
    
    /* Tabs */
    .stTabs > div > div > div > div {
        background: #f8f9fa;
        border-radius: 10px 10px 0 0;
        border: 1px solid #dee2e6;
        margin-bottom: 0;
    }
    
    .stTabs > div > div > div > div[aria-selected="true"] {
        background: var(--primary-color);
        color: white;
        border-color: var(--primary-color);
    }
    
    .stTabs > div > div > div > div[aria-selected="false"] {
        background: #f8f9fa;
        color: var(--dark-color);
        border-color: #dee2e6;
    }
    
    /* Sidebar buttons */
    .css-1d391kg .stButton > button {
        width: 100%;
        margin: 0.5rem 0;
        background: rgba(255, 255, 255, 0.1);
        border: 1px solid rgba(255, 255, 255, 0.2);
        color: white;
        backdrop-filter: blur(10px);
    }
    
    .css-1d391kg .stButton > button:hover {
        background: rgba(255, 255, 255, 0.2);
        border-color: rgba(255, 255, 255, 0.3);
        transform: translateY(-1px);
    }
    
    /* Form styling */
    .stForm {
        background: white;
        padding: 2rem;
        border-radius: 15px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        border: 1px solid #e9ecef;
        margin: 1rem 0;
    }
    
    /* Code blocks */
    .stCode {
        background: #f8f9fa;
        border: 1px solid #e9ecef;
        border-radius: 8px;
        padding: 1rem;
        font-family: 'Courier New', monospace;
    }
    
    /* Markdown styling */
    .stMarkdown {
        line-height: 1.6;
    }
    
    .stMarkdown p {
        margin-bottom: 1rem;
    }
    
    .stMarkdown ul, .stMarkdown ol {
        margin-left: 1.5rem;
        margin-bottom: 1rem;
    }
    
    .stMarkdown li {
        margin-bottom: 0.5rem;
    }
    
    /* Custom scrollbar */
    ::-webkit-scrollbar {
        width: 8px;
    }
    
    ::-webkit-scrollbar-track {
        background: #f1f1f1;
        border-radius: 4px;
    }
    
    ::-webkit-scrollbar-thumb {
        background: var(--primary-color);
        border-radius: 4px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: #5a67d8;
    }
    
    /* Loading spinner */
    .stSpinner {
        color: var(--primary-color);
    }
    
    /* Footer */
    .footer {
        text-align: center;
        padding: 2rem;
        color: #6c757d;
        font-size: 0.9rem;
        border-top: 1px solid #e9ecef;
        margin-top: 3rem;
    }
    
    /* Responsive design */
    @media (max-width: 768px) {
        .main .block-container {
            padding: 1rem;
            margin: 0.5rem;
        }
        
        .stButton > button {
            width: 100%;
            margin: 0.5rem 0;
        }
    }
    </style>
    """
    
    st.markdown(custom_css, unsafe_allow_html=True)

def apply_page_config():
    """Apply custom page configuration"""
    st.set_page_config(
        page_title="Smart Resume ATS",
        page_icon="🎯",
        layout="wide",
        initial_sidebar_state="expanded",
        menu_items={
            'Get Help': 'https://github.com/arunaussie7/Bhoomi-updated',
            'Report a bug': 'https://github.com/arunaussie7/Bhoomi-updated/issues',
            'About': "Smart Resume ATS with Advanced Analysis - Transform your resume into a job-winning document!"
        }
    )
