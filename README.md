# 🛍️ Customer Segmentation with K-Means Clustering

A machine learning project that segments customers into distinct groups based on their **Annual Income** and **Spending Score** using K-Means clustering algorithm. The project includes an interactive **Streamlit web app** for real-time customer segment prediction.

## 📊 Project Overview

Customer segmentation helps businesses understand different customer groups and tailor marketing strategies accordingly. By identifying spending patterns, companies can:
- Offer personalized products
- Target marketing campaigns effectively
- Improve customer satisfaction
- Optimize resource allocation

## ✨ Features

- **Data Analysis & Visualization**: Exploratory data analysis with pair plots and correlation analysis
- **K-Means Clustering**: Unsupervised learning to identify 5 distinct customer segments
- **Elbow Method**: Optimal cluster selection using WCSS (Within-Cluster Sum of Squares)
- **Model Evaluation**: Silhouette score for cluster quality assessment
- **Interactive Web App**: Real-time prediction interface built with Streamlit
- **Trained Model**: Pre-trained K-Means model saved as `kmeanmodel.pkl`

## 🎯 Customer Segments

The model identifies **5 customer segments**:

| Segment | Description | Target Strategy |
|---------|-------------|-----------------|
| **0** | High Income, High Spenders | Premium products, luxury offerings |
| **1** | Low Income, Low Spenders | Budget-friendly options, discounts |
| **2** | Average Income, Moderate Spenders | Mid-range products, loyalty programs |
| **3** | Young High Spenders | Trendy products, impulse buying focus |
| **4** | Elderly Low Spenders | Essential items, value-based marketing |

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/Rehman0110/kmeans-customer-clustering.git
   cd kmeans-customer-clustering
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv myenv
   source myenv/bin/activate  # On Windows: myenv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## 💻 Usage

### Run the Streamlit App

Launch the interactive web application:

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

### Use the App

1. Adjust the sliders to input customer details:
   - **Age**: 18–70 years
   - **Annual Income**: $10k–$150k
   - **Spending Score**: 1–100

2. Click **"🔍 Predict Segment"** to see which cluster the customer belongs to

3. View the segment description and marketing recommendations

### Explore the Jupyter Notebook

For detailed analysis and model training:

```bash
jupyter notebook cst_segmen.ipynb
```

The notebook includes:
- Data loading and exploration
- Elbow method visualization
- K-Means training
- Cluster visualization
- Model evaluation (Silhouette Score)
- Model serialization

## 📁 Project Structure

```
kmeans-customer-clustering/
├── app.py                    # Streamlit web application
├── cst_segmen.ipynb         # Jupyter notebook with analysis
├── requirements.txt          # Python dependencies
├── kmeanmodel.pkl           # Trained K-Means model
├── data/
│   └── Mall_Customers.csv   # Customer dataset
└── README.md                # Project documentation
```

## 📊 Dataset

**Source**: `Mall_Customers.csv`

**Features**:
- `CustomerID`: Unique identifier
- `Gender`: Male/Female
- `Age`: Customer age
- `Annual Income (k$)`: Yearly income in thousands
- `Spending Score (1-100)`: Score assigned based on spending behavior

**Clustering Features**: The model uses only `Annual Income` and `Spending Score` for segmentation.

## 🔧 Technologies Used

- **Python 3.x**
- **Pandas** & **NumPy**: Data manipulation
- **Matplotlib** & **Seaborn**: Data visualization
- **Scikit-learn**: K-Means clustering algorithm
- **Streamlit**: Interactive web application
- **Pickle**: Model serialization

## 📈 Model Performance

- **Algorithm**: K-Means with k-means++ initialization
- **Number of Clusters**: 5 (determined using Elbow Method)
- **Silhouette Score**: ~0.55 (Good clustering quality)
- **Random State**: 42 (for reproducibility)

## 🎨 Visualization

The project includes:
- **Elbow Method Plot**: WCSS vs. number of clusters
- **Scatter Plot**: Customer distribution across 5 clusters with centroids
- **Pair Plot**: Relationships between Age, Income, and Spending Score

## 🤝 Contributing

Contributions are welcome! To contribute:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## 👤 Author

**Rehman Khan**
- GitHub: [@Rehman0110](https://github.com/Rehman0110)

## 🙏 Acknowledgments

- Dataset: Mall Customers dataset
- Streamlit for the amazing web framework
- Scikit-learn for machine learning tools

---

⭐ **If you find this project helpful, please give it a star!**
