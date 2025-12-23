import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np

# --- 1. CONFIGURATION ---
st.set_page_config(
    page_title="EcoGenomics Pro",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- 2. VIBRANT UI THEME (CSS) ---
st.markdown("""
    <style>
    /* IMPORT FONTS */
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap');
    
    /* ANIMATED BACKGROUND */
    .stApp {
        background: radial-gradient(circle at 10% 20%, rgb(243, 255, 250) 0%, rgb(224, 242, 235) 90%);
        font-family: 'Poppins', sans-serif;
    }
    
    /* HEADER STYLING */
    .header-box {
        background: linear-gradient(135deg, #134E5E 0%, #71B280 100%); /* Vibrant Emerald to Sage */
        padding: 40px;
        border-radius: 20px;
        color: white;
        text-align: center;
        box-shadow: 0 10px 30px rgba(19, 78, 94, 0.3);
        margin-bottom: 30px;
        border: 1px solid rgba(255,255,255,0.2);
    }
    
    /* GLASS CARDS */
    .glass-card {
        background: rgba(255, 255, 255, 0.95);
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.07);
        backdrop-filter: blur(4px);
        border: 1px solid rgba(255, 255, 255, 0.18);
        margin-bottom: 20px;
        transition: transform 0.3s ease;
    }
    .glass-card:hover {
        transform: translateY(-5px); /* Hover Effect */
    }

    /* METRIC CONTAINERS */
    div[data-testid="metric-container"] {
        background-color: white;
        padding: 15px;
        border-radius: 12px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.05);
        border-left: 5px solid #71B280;
    }

    /* CUSTOM FOOTER */
    .footer {
        position: fixed; bottom: 0; left: 0; width: 100%;
        background: white; color: #555; text-align: center;
        padding: 10px; font-size: 0.85rem; border-top: 1px solid #eee;
        z-index: 999;
    }
    </style>
""", unsafe_allow_html=True)

# --- 3. SIDEBAR ---
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/2920/2920349.png", width=50)
    st.markdown("## **Control Panel**")
    
    st.markdown("### 📂 1. Upload Data")
    uploaded_file = st.file_uploader("Upload CSV", type=["csv"], label_visibility="collapsed")
    
    st.markdown("### 🎚️ 2. Thresholds")
    p_value_threshold = st.slider("P-value Cutoff", 0.0, 0.1, 0.05, format="%.4f")
    fc_threshold = st.slider("Log2 Fold Change", 0.0, 5.0, 1.0)
    
    st.markdown("---")
    st.markdown("""
        <div style="background-color: #e8f5e9; padding: 15px; border-radius: 10px; border: 1px solid #c8e6c9;">
            <small style="color: #2e7d32; font-weight: bold;">DEVELOPER</small><br>
            <h4 style="margin:0; color: #1b5e20;">Mujahid Ullah</h4>
            <p style="margin:0; font-size: 0.8rem; color: #555;">BS Bioinformatics</p>
            <p style="margin:0; font-size: 0.8rem; color: #555;"><b>Hazara University</b></p>
        </div>
    """, unsafe_allow_html=True)

# --- 4. MAIN LAYOUT ---

# HEADER
st.markdown("""
    <div class="header-box">
        <h1 style="margin:0;">🧬 EcoGenomics Pro</h1>
        <p style="margin-top:10px; opacity:0.9; font-size:1.2rem;">Advanced RNA-Seq Analysis Dashboard</p>
    </div>
""", unsafe_allow_html=True)

if uploaded_file is not None:
    # --- DATA PROCESSING ---
    df = pd.read_csv(uploaded_file)
    
    # Auto-Map Columns
    cols = df.columns
    gene_col = next((c for c in cols if c.lower() in ['gene', 'symbol', 'name']), cols[0])
    fc_col = next((c for c in cols if 'log' in c.lower() and 'fc' in c.lower()), cols[1] if len(cols)>1 else cols[0])
    pval_col = next((c for c in cols if 'p' in c.lower() and 'val' in c.lower()), cols[2] if len(cols)>2 else cols[0])

    # Calculations
    df[pval_col] = df[pval_col].replace(0, 1e-300)
    df['neg_log10_pvalue'] = -np.log10(df[pval_col])
    
    conditions = [
        (df[pval_col] < p_value_threshold) & (df[fc_col] > fc_threshold),
        (df[pval_col] < p_value_threshold) & (df[fc_col] < -fc_threshold)
    ]
    df['Category'] = np.select(conditions, ['Upregulated', 'Downregulated'], default='Not Significant')

    # --- DASHBOARD METRICS ---
    st.markdown("### 📊 Live Analysis Results")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Genes", len(df), "Sequenced")
    c2.metric("Upregulated", len(df[df['Category']=='Upregulated']), "High Exp", delta_color="normal")
    c3.metric("Downregulated", len(df[df['Category']=='Downregulated']), "Low Exp", delta_color="inverse")
    c4.metric("Significance Threshold", f"P < {p_value_threshold}", "Strictness")

    # --- TABS FOR RESULTS (CLEANER UI) ---
    tab1, tab2, tab3 = st.tabs(["📈 Volcano Plot", "📋 Top Candidates (Smart Table)", "📥 Export"])

    with tab1:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        
        # Interactive Search inside the plot tab
        search_gene = st.text_input("🔍 Highlight a specific gene:", placeholder="Enter gene symbol (e.g., TP53)...")
        
        # Colors
        colors = {"Upregulated": "#EF553B", "Downregulated": "#636EFA", "Not Significant": "#d3d3d3"}
        
        fig = px.scatter(
            df, x=fc_col, y='neg_log10_pvalue', color='Category',
            hover_name=gene_col, color_discrete_map=colors,
            template="simple_white", height=600,
            title=f"Differential Expression Analysis (n={len(df)})"
        )
        
        # Add Search Highlight
        if search_gene:
            found = df[df[gene_col].astype(str).str.contains(search_gene, case=False)]
            if not found.empty:
                fig.add_scatter(x=found[fc_col], y=found['neg_log10_pvalue'], mode='markers', 
                                marker=dict(color='black', size=15, symbol='circle-open', line=dict(width=3)), 
                                name='Search Match')

        st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with tab2:
        st.markdown("### 🧬 Top Significant Genes")
        st.info("This table automatically highlights the most biologically significant targets.")
        
        # Filter only significant
        sig_df = df[df['Category'] != 'Not Significant'].copy()
        
        # Sort by significance
        sig_df = sig_df.sort_values(by='neg_log10_pvalue', ascending=False).head(50)
        
        # SMART DATAFRAME (The High-Tech Part)
        st.dataframe(
            sig_df[[gene_col, fc_col, pval_col, 'Category']],
            use_container_width=True,
            column_config={
                fc_col: st.column_config.ProgressColumn(
                    "Fold Change Magnitude",
                    help="Visual representation of fold change",
                    format="%.2f",
                    min_value=-10,
                    max_value=10,
                ),
                pval_col: st.column_config.NumberColumn(
                    "P-Value",
                    format="%.2e"
                )
            }
        )

    with tab3:
        st.success("Analysis Complete. Download your filtered dataset below.")
        csv = sig_df.to_csv().encode('utf-8')
        st.download_button(
            "📥 Download Significant Candidates (CSV)",
            csv,
            "significant_genes.csv",
            "text/csv",
            key='download-csv'
        )

else:
    # --- LANDING PAGE (VIBRANT) ---
    c1, c2 = st.columns([1.5, 1])
    
    with c1:
        st.markdown("""
        <div class="glass-card" style="padding: 40px;">
            <h2 style="color: #134E5E;">👋 Welcome, Mujahid.</h2>
            <p style="font-size: 1.1rem; color: #555;">
                Your <b>EcoGenomics Pro</b> suite is ready. This tool allows for rapid identification 
                of genetic markers using statistical thresholding.
            </p>
            <hr style="border-top: 1px solid #eee;">
            <p><b>📌 To begin your analysis:</b></p>
            <ol>
                <li>Upload your RNA-Seq CSV file.</li>
                <li>Set your P-value constraints.</li>
                <li>Identify top targets in the "Candidates" tab.</li>
            </ol>
            <br>
            <div style="background-color: #e3f2fd; padding: 15px; border-radius: 8px; border-left: 5px solid #2196f3;">
                ℹ️ <b>Note:</b> Optimized for <b>Human & Plant</b> genomic datasets.
            </div>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        # Example Data Card
        st.markdown('<div class="glass-card"><h4>📋 Data Template</h4>', unsafe_allow_html=True)
        st.markdown("Your CSV must match this structure:")
        dummy_data = pd.DataFrame({
            'Gene': ['BRCA1', 'TP53', 'EGFR'],
            'Log2FC': [-2.4, 3.1, 0.5],
            'P-Value': [0.0001, 0.002, 0.65]
        })
        st.table(dummy_data)
        st.caption("Auto-detection of columns is enabled.")
        st.markdown('</div>', unsafe_allow_html=True)

# --- FOOTER ---
st.markdown('<div class="footer">Developed by <b>Mujahid Ullah</b> | Hazara University | 2025 Research Suite</div>', unsafe_allow_html=True)
