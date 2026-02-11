
import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import matplotlib.pyplot as plt

st.set_page_config(page_title="Commodity Intelligence Dashboard", layout="wide")

@st.cache_data
def load_data():
    df = pd.read_csv("combined_commodities_weekly.csv")
    df["date"] = pd.to_datetime(df["date"])
    df = df.sort_values("date")
    return df

df = load_data()

st.title("Commodity Intelligence Dashboard")

commodity = st.selectbox(
    "Select Commodity",
    ["gold", "silver", "copper"]
)

st.subheader(f"{commodity.capitalize()} Candlestick Chart")

fig = go.Figure(
    data=[
        go.Candlestick(
            x=df["date"],
            open=df[f"{commodity}_open"],
            high=df[f"{commodity}_high"],
            low=df[f"{commodity}_low"],
            close=df[f"{commodity}_close"],
        )
    ]
)

fig.update_layout(
    height=600,
    xaxis_rangeslider_visible=False
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
st.subheader("Correlation Matrix (Close Prices)")

close_cols = [col for col in df.columns if "close" in col]
corr_matrix = df[close_cols].corr()

st.dataframe(corr_matrix)

st.subheader("Correlation Heatmap")

fig2, ax = plt.subplots()
im = ax.imshow(corr_matrix)
ax.set_xticks(range(len(close_cols)))
ax.set_yticks(range(len(close_cols)))
ax.set_xticklabels(close_cols, rotation=45, ha="right")
ax.set_yticklabels(close_cols)

for i in range(len(close_cols)):
    for j in range(len(close_cols)):
        ax.text(j, i, round(corr_matrix.iloc[i, j], 2),
                ha="center", va="center")

st.pyplot(fig2)
