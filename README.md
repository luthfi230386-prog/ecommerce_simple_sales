# E-Commerce Sales Dashboard & Customer Behavior Insights

**Project type:** Kaggle-style data analysis notebook for portfolio  
**Topic:** E-commerce transaction analysis (RFM, clustering, visualizations)  
**Author:** Luthfi

## What's included
- `analysis.ipynb` - Jupyter Notebook with step-by-step EDA, RFM, clustering, and visualizations using Python (pandas, matplotlib, scikit-learn).
- `data/sample_ecommerce.csv` - small synthetic sample dataset so the notebook can run out-of-the-box.
- `src/analysis.py` - same analysis as a runnable script.
- `requirements.txt` - Python dependencies.
- `README.md` - this file.
- `LICENSE` - MIT License.

## Notes about the full dataset
This project references the popular public dataset "E-Commerce Data (UCI)" commonly found on Kaggle:
https://www.kaggle.com/datasets/carrie1/ecommerce-data

I have **not** included the full Kaggle dataset due to licensing and download constraints. 
To run the notebook on the full dataset:
1. Download the dataset from Kaggle and upload it to the notebook environment (Kaggle Notebook `/kaggle/input/...`) or place it in `data/` as `data.csv`.
2. Update the file path in the notebook (cell near the top) if needed.

## How to run
1. Create a Python venv: `python -m venv venv && source venv/bin/activate`
2. Install: `pip install -r requirements.txt`
3. Start Jupyter and open `analysis.ipynb`, or run `python src/analysis.py`

## Files to customize
- `analysis.ipynb` contains clear markdown cells you can edit for a portfolio description.
- Replace sample data with the full Kaggle dataset for richer results.

Enjoy — and good luck with your portfolio! 🚀