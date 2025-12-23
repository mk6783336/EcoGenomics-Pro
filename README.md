# 🧬 VolcanoViz: RNA-Seq Expression Visualizer

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

**VolcanoViz** is a professional, interactive web application for visualizing differential gene expression data from RNA-Seq experiments. Built with Streamlit and Plotly, it provides researchers with instant, publication-ready volcano plots.

![VolcanoViz Demo](https://via.placeholder.com/800x400/667eea/ffffff?text=VolcanoViz+Interactive+Volcano+Plot)

---

## 🎯 Features

✨ **Interactive Visualization**
- Dynamic volcano plots with color-coded gene regulation
- Hover tooltips showing gene names and statistics
- Zoom, pan, and export capabilities

🎛️ **Flexible Controls**
- Adjustable p-value and fold change thresholds
- Smart column mapping for any CSV format
- Real-time plot updates

📊 **Data Analysis**
- Automatic -log10 p-value transformation
- Summary statistics dashboard
- Categorization of up/downregulated genes

💾 **Export Functionality**
- Download filtered significant genes as CSV
- Export high-resolution plots

---

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Installation

1. **Clone or download this repository**
   ```bash
   cd volcano-plate
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   streamlit run app.py
   ```

4. **Open your browser**
   - The app will automatically open at `http://localhost:8501`
   - If not, navigate to the URL shown in your terminal

---

## 📖 Usage Guide

### Step 1: Prepare Your Data

Your CSV file should contain at least three columns:
- **Gene identifier** (e.g., gene symbol, Ensembl ID)
- **Log2 Fold Change** (expression change on log2 scale)
- **P-value** (statistical significance)

**Example CSV structure:**
```csv
gene,log2FoldChange,pvalue
TP53,2.5,0.001
BRCA1,-3.2,0.0001
EGFR,0.5,0.3
MYC,4.1,0.00001
KRAS,-2.8,0.002
```

### Step 2: Upload Your Data

1. Click **"Browse files"** in the sidebar
2. Select your CSV file
3. The app will automatically detect common column names

### Step 3: Map Columns (if needed)

If auto-detection doesn't work:
1. Use the dropdown menus in the sidebar
2. Map your columns to:
   - Log2 Fold Change
   - P-value
   - Gene Name

### Step 4: Adjust Thresholds

Customize significance cutoffs:
- **P-value threshold** (default: 0.05)
- **Log2 Fold Change threshold** (default: 1.0)

The plot updates in real-time!

### Step 5: Analyze Results

- **Red points**: Significantly upregulated genes
- **Blue points**: Significantly downregulated genes
- **Gray points**: Not significant

Hover over points to see gene details.

### Step 6: Export Data

Click **"Download Significant Genes"** to export filtered results as CSV.

---

## 🧪 Sample Data

A sample dataset (`sample_data.csv`) is included for testing. It contains realistic RNA-Seq differential expression results with ~100 genes.

To use it:
```bash
streamlit run app.py
```
Then upload `sample_data.csv` from the sidebar.

---

## 🔬 Technical Approach

### Volcano Plot Methodology

A volcano plot is a scatter plot that combines:
- **Statistical significance** (p-value) on the Y-axis
- **Biological significance** (fold change) on the X-axis

**Key transformations:**
1. **-log10(p-value)**: Converts small p-values to large positive numbers
   - p = 0.05 → -log10(0.05) ≈ 1.3
   - p = 0.001 → -log10(0.001) = 3.0

2. **log2(Fold Change)**: Symmetrically represents up/down regulation
   - 2-fold increase → log2(2) = 1
   - 2-fold decrease → log2(0.5) = -1

**Significance criteria:**
- Genes in **top-right**: Highly upregulated + significant
- Genes in **top-left**: Highly downregulated + significant

---

## 🛠️ Technology Stack

- **[Streamlit](https://streamlit.io/)**: Web framework for data apps
- **[Pandas](https://pandas.pydata.org/)**: Data manipulation
- **[Plotly](https://plotly.com/python/)**: Interactive visualizations
- **[NumPy](https://numpy.org/)**: Numerical computations

---

## 📈 Future Enhancements

Potential improvements for v2.0:
- [ ] Multiple file comparison
- [ ] Gene Ontology (GO) enrichment analysis
- [ ] Pathway visualization integration
- [ ] Custom color schemes
- [ ] Batch processing mode
- [ ] PDF report generation

---

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests

---

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

## 👨‍💻 Author

**Your Name**  
Bioinformatics Researcher  
[GitHub](https://github.com/yourusername) | [LinkedIn](https://linkedin.com/in/yourprofile)

---

## 🙏 Acknowledgments

- Inspired by common bioinformatics workflows
- Built for researchers who need quick, reliable visualization tools
- Perfect for scholarship portfolios and academic presentations

---

## 📧 Contact

For questions or collaboration opportunities:
- Email: your.email@example.com
- GitHub Issues: [Report a bug](https://github.com/yourusername/volcanoviz/issues)

---

**⭐ If you find this tool useful, please consider starring the repository!**
