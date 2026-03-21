# 🎬 **Netflix Movies & TV Shows Clustering**

[
[
[
[

**GUVI Data Science Project**  
*Unsupervised clustering to discover Netflix content segments for personalized recommendations and catalog analysis*

***

## 📋 **Quick Summary**

| Model | Silhouette Score | Davies-Bouldin | Clusters | Noise | Recommended |
|-------|------------------|----------------|----------|-------|-------------|
| **K-Means (k=12)** | **0.313** | **1.254** | **12** | **0%** | ✅ **Primary**  |
| Hierarchical (k=12) | 0.308 | 1.351 | 12 | 0% |  |
| **DBSCAN (eps=1.5)** | **0.370** | 1.466 | **50** | **5.6%** | Validation  |

**Primary model:** K-Means (k=12) for business-friendly, interpretable segments.  
**Validation:** DBSCAN confirms finer sub-structure exists.

***

## 📁 **Repository Structure**

```
DS-Netflix-Movies-TV-Shows/
├── README.md                    # 📄 This file
├── requirements.txt             # 📦 Dependencies
├── app/
│   ├── app.py                  # 🌐 Streamlit interactive explorer
│   └── NETFLIX-MOVIES-AND-TV-SHOWS-CLUSTERING.csv  # 📊 PCA + cluster labels
├── data/
│   └── netflix_cleaned.csv     # 🧹 7,777 rows × 16 cols (post-EDA)
├── notebooks/
│   ├── 01_eda.ipynb            # 🔍 EDA + cleaning pipeline
│   └── 02_clustering_modeling.ipynb  # 🤖 Feature engineering + models
├── images/
│   ├── clustering_modeling_plots/  # 📈 Model visualizations (PCA, elbow, t-SNE)
│   └── eda_plots/              # 📊 EDA charts
└── reports/
    └── Netflix-Movies-and-TV-Shows-Clustering.pdf  # 📑 Final report
```

***

## 🚀 **How to Run**

### 1. **Install Dependencies**
```bash
pip install -r requirements.txt
```

### 2. **Run Notebooks (Recommended Order)**
```bash
jupyter notebook notebooks/
```
- `01_eda.ipynb` → `02_clustering_modeling.ipynb`

### 3. **Launch Streamlit App**
```bash
cd app
streamlit run app.py
```
*Opens: `http://localhost:8501`*

***

## 📊 **Dataset & Features**

### **Raw Data** (7,787 titles)
```
show_id, type, title, director, cast, country, date_added, 
release_year, rating, duration, listed_in, description
``` 

### **Engineered Features** (15 total for clustering)
```
content_age (2025-release_year)
duration_numeric (minutes or seasons×30)
genre_count
title_len
type_TV Show
is_international_movies, is_dramas, is_comedies, 
is_international_tv_shows, is_documentaries, 
is_action_&_adventure, is_tv_dramas, etc.
```
*All scaled with StandardScaler*

***

## 🧠 **Key Insights - Example Clusters (K-Means k=12)**

| Cluster | Size | Dominant Type | Key Characteristics |
|---------|------|---------------|-------------------|
| **0** | 485 | **Movies** | **Stand-up Comedy**, US, short duration  |
| **2** | 725 | **TV Shows** | **International TV**, South Korea focus |
| **5** | 696 | **TV Shows** | **TV Dramas**, multiple seasons |
| **10** | 729 | **Movies** | **International Movies**, India-heavy  |

***

## 🎯 **Business Applications**

- **Recommendations**: "Users who like Cluster 2 (International TV) will enjoy these 725 titles"
- **Content Strategy**: Identify gaps (e.g., underrepresented Kids TV?)
- **Marketing**: Campaigns like "Weekend Stand-up Comedy Marathon"
- **A/B Testing**: Compare K-Means vs DBSCAN recommendations

***

## 📦 **requirements.txt**
```
pandas
numpy
scikit-learn
matplotlib
seaborn
plotly
streamlit
jupyter
```

## 👨‍💻 **Author**
**David Raj**  
*Data Analyst* | TCS  
[GitHub](https://github.com/David-JR-DS) | [Repo](https://github.com/David-JR-DS/DS-Netflix-Movies-TV-Shows) 

***

**⭐ Star this repo if it helped you!**
