import pandas as pd
import streamlit as st
import plotly.express as px

st.set_page_config(page_title="Netflix Clustering Explorer", layout="wide")

@st.cache_data
def load_data():
    df = pd.read_csv("C:\\Users\\david\\OneDrive\\Documents\\MT48-DS-David\\GUVI DS Projects\\Netflix-Movies & TV Shows\\notebooks\\data\\netflix_with_clusters.csv")
    return df

df = load_data()

st.title("🧠 Netflix Movies & TV Shows – Clustering Explorer")

st.markdown(
    """
**Interactive demo of your clustering project.**  
Switch between K-Means (k=12) and DBSCAN (eps=1.5) in the sidebar.  
Select a cluster to see titles, genres, and PCA visualization.
"""
)

# ---------------- Sidebar ---------------- #
st.sidebar.header("Controls")

# Model selection
model_label = st.sidebar.selectbox(
    "Clustering model",
    ["K-Means (k=12)", "DBSCAN (eps=1.5)"]
)

if model_label.startswith("K-Means"):
    cluster_col = "cluster_kmeans"
    metric_text = "Silhouette **0.313**, Davies-Bouldin **1.254**, 12 clusters"
else:
    cluster_col = "cluster_dbscan"
    metric_text = "Silhouette **0.370**, Davies-Bouldin **1.466**, 50 clusters, ~5.6% noise"

# Cluster selection
all_ids = sorted(df[cluster_col].unique())
cluster_options = ["All clusters"] + [str(c) for c in all_ids if c != -1]
selected_cluster = st.sidebar.selectbox("Cluster", cluster_options)

st.sidebar.markdown("**Model metrics:**")
st.sidebar.markdown(metric_text)

# ---------------- Filtered data ---------------- #
if selected_cluster == "All clusters":
    df_view = df.copy()
    subtitle = "All clusters"
else:
    cid = int(selected_cluster)
    df_view = df[df[cluster_col] == cid].copy()
    subtitle = f"Cluster {cid} ({len(df_view)} titles)"

st.subheader(f"{model_label} – {subtitle}")

# ---------------- PCA Scatter Plot ---------------- #
if {"pca1", "pca2"}.issubset(df.columns):
    fig = px.scatter(
        df_view,
        x="pca1",
        y="pca2",
        color=df_view[cluster_col].astype(str),
        hover_data=["title", "type", "rating", "listed_in"],
        color_discrete_sequence=px.colors.qualitative.Plotly,  # ✅ Fixed here
        height=650,
        title="PCA 2D Projection (PC1 + PC2)"
    )
    fig.update_layout(
        xaxis_title="PC1 (~19% variance)",
        yaxis_title="PC2 (~16% variance)",
        legend_title="Cluster ID"
    )
    st.plotly_chart(fig, use_container_width=True)
else:
    st.warning("❌ PCA columns 'pca1'/'pca2' not found. Run the export cell in your notebook.")

# ---------------- Cluster Summary ---------------- #
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total titles", len(df_view))

with col2:
    if "type" in df.columns:
        st.subheader("Type breakdown")
        st.dataframe(
            df_view["type"].value_counts(normalize=True).round(2) * 100,
            use_container_width=True
        )

with col3:
    if "listed_in" in df.columns:
        st.subheader("Top genres")
        genres = df_view["listed_in"].str.split(",").explode().str.strip()
        st.dataframe(genres.value_counts().head(5), use_container_width=True)

# ---------------- Sample Titles Table ---------------- #
st.markdown("### 📺 Sample titles from this selection")

cols_to_show = ["title", "type", "rating", "duration", "listed_in", cluster_col]
cols_to_show = [c for c in cols_to_show if c in df_view.columns]

if not df_view.empty:
    st.dataframe(
        df_view[cols_to_show].head(20),
        use_container_width=True,
        height=400
    )
else:
    st.info("No titles match this selection.")

# ---------------- Footer ---------------- #
st.markdown("---")
st.caption("Made for GUVI DS Project • Powered by Streamlit + Plotly")
