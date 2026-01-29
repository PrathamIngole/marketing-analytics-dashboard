# importing modules and packages
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.metrics import r2_score, mean_absolute_error
from sklearn.preprocessing import StandardScaler
import streamlit as st
import pandas as pd
import altair as alt


# -----------------------------
# Title
# -----------------------------
st.title("Marketing Analytics Dashboard")

# -----------------------------
# Load & clean data
# -----------------------------
df = pd.read_csv("data/marketing_campaign_dataset.csv")

# dataset columns [
    # Campaign_ID
    # Company
    # Campaign_Type
    # Target_Audience
    # Duration
    # Channel_Used
    # Conversion_Rate
    # Acquisition_Cost
    # ROI
    # Location
    # Language
    # Clicks
    # Impressions
    # Engagement_Score
    # Customer_Segment
    # Date
# ]

df["Date"] = pd.to_datetime(df["Date"])

# ensure numeric for ROI
df["ROI"] = pd.to_numeric(df["ROI"], errors="coerce")

# ensure numeric for Conversion Rate
df["Conversion_Rate"] = pd.to_numeric(df["Conversion_Rate"], errors="coerce")

# ensure numeric for Acquisition Cost (currency cleanup)
df["Acquisition_Cost"] = (
    df["Acquisition_Cost"]
    .astype(str)
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
)
df["Acquisition_Cost"] = pd.to_numeric(df["Acquisition_Cost"], errors="coerce")

# -----------------------------
# Sidebar filters
# -----------------------------
st.sidebar.title("Filters")

# select channels from dropdown
selected_channels = st.sidebar.multiselect(
    "Select Channels",
    df["Channel_Used"].unique()
)

# check if channel selected
if selected_channels:
    df = df[df["Channel_Used"].isin(selected_channels)]

# select Campaign_Type 
selected_Campaign_Type = st.sidebar.multiselect(
    "Select Campaign Type",
    df["Campaign_Type"].unique()
)

# check if selected campaign type and apply visually
if selected_Campaign_Type :
    df = df[df["Campaign_Type"].isin(selected_Campaign_Type)]

# select date from dropdown
min_date = df["Date"].min()
max_date = df["Date"].max()

selected_date = st.sidebar.date_input(
    "Choose date range",
    [min_date.date(), max_date.date()]
)

# check the range of the selected date
if len(selected_date) == 2:
    start_date, end_date = selected_date
    start_date = pd.to_datetime(start_date)
    end_date = pd.to_datetime(end_date)

    df = df[(df["Date"] >= start_date) & (df["Date"] <= end_date)]

# -----------------------------
# KPIs
# -----------------------------
st.subheader("Key Performance Indicators")

# divide full length into 3 columns
col1, col2, col3 = st.columns(3)

# col 1 for ROI 
with col1:
    avg_ROI = df["ROI"].mean()
    st.metric("Average ROI", round(avg_ROI, 2))

# col 2 for Convrsion Rate
with col2:
    avg_cr = df["Conversion_Rate"].mean()
    st.metric("Average Conversion Rate", round(avg_cr, 4))

# col 3 for Acquisiton Cost
with col3:
    avg_cost = df["Acquisition_Cost"].mean()
    if pd.isna(avg_cost):
        st.metric("Average Acquisition Cost", "N/A")
    else:
        st.metric("Average Acquisition Cost", f"${avg_cost:,.0f}")

# -----------------------------
# Average ROI by Channel
# -----------------------------
st.subheader("Average ROI by Channel")

roi_by_channel = (
    df.groupby("Channel_Used")["ROI"]
    .mean()
    .sort_values(ascending=False)
    .reset_index()
)

roi_chart = (
    alt.Chart(roi_by_channel)
    .mark_bar()
    .encode(
        x=alt.X("ROI:Q", title="Average ROI"),
        y=alt.Y("Channel_Used:N", sort="-x", title="Channel"),
        tooltip=["Channel_Used", "ROI"]
    )
)

st.altair_chart(roi_chart, use_container_width=True)

# -----------------------------
# Average Acquisition Cost by Channel
# -----------------------------
cost_by_channel = (
    df.groupby("Channel_Used")["Acquisition_Cost"]
    .mean()
    .sort_values(ascending=False)
    .reset_index()
)

# 🔧 FIX: enforce numeric after groupby (Altair strict)
cost_by_channel["Acquisition_Cost"] = pd.to_numeric(
    cost_by_channel["Acquisition_Cost"], errors="coerce"
)

cost_channel_chart = (
    alt.Chart(cost_by_channel)
    .mark_bar()
    .encode(
        x=alt.X("Acquisition_Cost:Q", title="Avg Acquisition Cost"),  # 🔧 FIX (typo)
        y=alt.Y("Channel_Used:N", sort="-x", title="Channel"),
        tooltip=["Channel_Used", "Acquisition_Cost"]
    )
)

st.altair_chart(cost_channel_chart, use_container_width=True)

# -----------------------------
# Average Acquisition Cost by Campaign Type
# -----------------------------
cost_by_campaign_type = (
    df.groupby("Campaign_Type")["Acquisition_Cost"]
    .mean()
    .sort_values(ascending=False)
    .reset_index()
)

# (chart will come later — good to pause here)

# --------------------------------------------------
# Prepare data for scatter plot
# --------------------------------------------------

# We only select columns needed for the scatter plot
# Each row will represent ONE campaign instance
scatter_df = df[
    [
        "Acquisition_Cost", 
        "ROI", 
        "Campaign_Type", 
        "Channel_Used"
    ]
].copy()

# Drop rows where cost or ROI is missing
scatter_df = scatter_df.dropna(subset = ["Acquisition_Cost", "ROI"])

# debug-Check (temporary)
# st.write("Scatter rows : ", scatter_df.shape[0])
# st.write(scatter_df.head(10))

# --------------------------------------------------
# Reduce data size for visualization (sampling)
# --------------------------------------------------

# If dataset is large, randomly sample points
# This keeps the pattern but improves performance
if len(scatter_df) > 5000 :
    scatter_df = scatter_df.sample(5000, random_state= 42)

# --------------------------------------------------
# Basic scatter plot (minimal)
# --------------------------------------------------

st.subheader("ROI vs Acquisition Cost")

# base scatter plot (points)
scatter_chart = (
    alt.Chart(scatter_df)
    .mark_circle(
        size=40,        # smaller dots
        opacity=0.4     # transparency to see density
    )
    .encode(
        x = alt.X(
            "Acquisition_Cost:Q",
            title = "Acquisition Cost"
        ),
        y = alt.Y(
            "ROI:Q",
            title = "Return On Investment (ROI)"
        ),
        color = alt.Color(
            "Campaign_Type",
            legend = alt.Legend(title="Campign Type")
        ),
        tooltip = [
            "Campaign_Type",
            "Channel_Used", 
            "Acquisition_Cost",
            "ROI"
        ]
    )
)

# Compute medians for quadrant boundaries

# Median acquisition cost (x-axis divider)
median_cost = scatter_df["Acquisition_Cost"].median()

# Median ROI (y-axis divider)
median_roi = scatter_df["ROI"].median() 

# Vertical Medium Line (Cost)
vertical_Line = (
    alt.Chart(pd.DataFrame({"Acquisition_Cost":[median_cost]}))
    .mark_rule(
        color= "red",
        strokeDash=[6,4]
    )
    .encode(x = "Acquisition_Cost:Q")
)

# Horizontal Medium Line (ROI)
horizontal_line = (
    alt.Chart(pd.DataFrame({"ROI":[median_roi]}))
    .mark_rule(
        color = "red",
        strokeDash = [6, 4]
    )
    .encode(
        y = "ROI:Q"
    )
)

# Combine points and medium lines 
quadrant_chart = scatter_chart + vertical_Line + horizontal_line

# render Chart
st.altair_chart(quadrant_chart, use_container_width=True)


# --------------------------------------------------
#   Key Insights & Conclusions
# --------------------------------------------------

st.subheader("Key Insights & Conclusions")

st.markdown("""
**1. Cost vs ROI Trade-off**
- Campaigns with higher acquisition costs do not always generate higher ROI.
- Several high-cost campaigns fall below the median ROI line, indicating inefficiency.

***2. High-Value Opportunities***
- Campaigns in the *high ROI, low cost* quadrant represent the best opportunities for scaling.
- These campaigns should be prioritized in future budget allocation.

**3. Campaign Type Patterns**
- Influencer and Search campaigns tend to cluster at higher costs.
- Email campaigns generally show lower acquisition costs with stable ROI.

**4. Optimization Opportunities**
- Campaigns in the *low ROI, high cost* quadrant should be reviewed or discontinued.
- Low-cost but low-ROI campaigns may benefit from better targeting or messaging.

""")

# --------------------------------------------------
#   Define ML features and target
# --------------------------------------------------

# Target variable (what we want to predict)
y = df["ROI"]

# Feature variable  (what we use to predict ROI) 
X = df[
    [
        "Acquisition_Cost",     # Cost strongly affects ROI
        "Clicks",               # engagement proxy
        "Impressions",          # exposure proxy
        "Engagement_Score"      # quality metric
    ]
]

# we need to remove the missing values (ML cannot handle NaN)
ml_df = pd.concat([X, y], axis= 1).dropna()

# to check 
# st.write(ml_df.head())

# Re-split after cleaning
X = ml_df.drop(columns="ROI")

y = ml_df["ROI"]

# --------------------------------------------------
#    Train-test split
#
# from sklearn.model_selection import train_test_split
# --------------------------------------------------

# 80% training - 20% testing
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size= 0.2,
    random_state=42
)

# --------------------------------------------------
#   Train Linear Regression model
# 
# from sklearn.linear_model import LinearRegression
# --------------------------------------------------

# Create model  
model = LinearRegression()

# Train model
model.fit(X_train, y_train) 

# --------------------------------------------------
#     Model evaluation
# 
# from sklearn.metrics import r2_score, mean_absolute_error
# --------------------------------------------------

# Prediction
y_pred = model.predict(X_test)

# metrics
r2 = r2_score(y_test, y_pred)
mae = mean_absolute_error(y_test, y_pred)

# logging the outcomes
st.subheader("ML model performance")

st.write(f"Coefficient of Determination (R²) score : {r2:.3f}")
st.write(f"Mean Absolute Error : {mae:.2f}")

# --------------------------------------------------
#      Feature scaling
# 
# from sklearn.preprocessing import StandardScale
# --------------------------------------------------

# Create Scale
scaler = StandardScaler()

# Fit Scaler ONLY on training Data
X_train_scaled = scaler.fit_transform(X_train)

# Apply Same transformation to test data 
X_test_scaled = scaler.fit_transform(X_test)

# --------------------------------------------------
#     Train Ridge Regression model
# 
# from sklearn.linear_model import Ridge    
# --------------------------------------------------

# Create Ridge model 
ridge_model = Ridge(alpha=1.0)

# Trained Model on scaled Data
ridge_model.fit(X_train_scaled, y_train)

# Predictions  
y_pred_ridge = ridge_model.predict(X_test_scaled)

# Evaluation
r2_ridge = r2_score(y_test, y_pred_ridge)
mae_ridge = mean_absolute_error(y_test, y_pred_ridge)


# logging the outcomes 
st.subheader("Improved Model Performance (Ridge Regression)")
st.write(f"R² Score: {r2_ridge:.3f}")
st.write(f"Mean Absolute Error: {mae_ridge:.2f}")

# --------------------------------------------------
#     Extract feature importance (coefficients)
# --------------------------------------------------

# Create a DataFrame mapping features to coefficients
feature_importance = pd.DataFrame({ 
    "Feature" : X_train.columns,
    "Coefficient" : ridge_model.coef_
})

feature_importance["Abs_Coefficient"] = feature_importance["Coefficient"].abs()
feature_importance = feature_importance.sort_values(
    by = "Abs_Coefficient",
    ascending = False
)

# --------------------------------------------------
#     Feature importance bar chart
# --------------------------------------------------

importance_chart = (
    alt.Chart(feature_importance)
    .mark_bar()
    .encode(
        x = alt.X(
            "Coefficient:Q",
            title = "Coefficient value"
        ),
        y = alt.Y(
            "Feature:N",
            sort="-x",
            title = "Feature"
        ),
        tooltip = ["Feature", "Coefficient"]
    )
)


st.subheader("Feature Importance (Ridge Expression)")
st.write(feature_importance)
st.altair_chart(importance_chart, use_container_width=True)

# --------------------------------------------------
#    Prepare prediction comparison
# --------------------------------------------------

pred_df = pd.DataFrame({
    "Actual_ROI" : y_test, 
    "Predicted_ROI" : y_pred_ridge
})

# check - in
# st.write(pred_df)

# --------------------------------------------------
#     Actual vs Predicted scatter plot
# --------------------------------------------------

# showing the differece 
st.subheader("Actual v/s Predicted ROI")

pred_chart = (
    alt.Chart(pred_df)
    .mark_circle(size = 60, opacity = 0.5)
    .encode(
        x = alt.X("ActualROI:Q", title = "Actual ROI"),
        y = alt.Y("Predicted_ROI:Q", title= "Predicted ROI"),
        tooltip = ["Actual_ROI", "Predicted_ROI"]
    )
)

# Reduce points for visualization clarity
if len(pred_df) > 3000:
    pred_df = pred_df.sample(3000, random_state=42)
        
# Reference diagonal (perfect prediction line)

min_val = min(pred_df["Actual_ROI"].min(), pred_df["Predicted_ROI"].min())
max_val = max(pred_df["Actual_ROI"].max(), pred_df["Predicted_ROI"].max())

diagonal_df = pd.DataFrame({
    "x": [min_val, max_val],
    "y": [min_val, max_val]
})

diagonal = (
    alt.Chart(diagonal_df)
    .mark_line(color="white", strokeDash=[6, 6])
    .encode(
        x="x:Q",
        y="y:Q"
    )
)

# logging chart
st.altair_chart(pred_chart + diagonal, use_container_width=True)

# --------------------------------------------------
# STEP 20: Interactive ROI Prediction UI
# --------------------------------------------------

st.subheader("Predict ROI for a New Campaign")

# ---------------------------
# User inputs for prediction
# ---------------------------

# Acquisition cost input
input_Cost = st.number_input(
    "Acquisition Cost",
    min_value=0.0,
    value = 10000.0,
    step = 500.0 
)

# Clicks Input 
input_Clicks = st.number_input(
    "Number of Clicks",
    min_value=0,
    value=5000,
    step=100
)

# Impressions Input
input_Impressions = st.number_input(
    "Number of Impression",
    min_value=0,
    value=50000,
    step=1000
)

# Engagement Score Input
input_Engagement = st.number_input(
    "Engagement Score",
    min_value= 1,
    max_value = 10,
    value = 5
)

# -----------------------------------
# Prepare input data for prediction
# -----------------------------------

# Convert user inputs into a DataFrame
# Column order MUST match training data
input_df = pd.DataFrame(
    [[
        input_Cost,
        input_Clicks,
        input_Impressions,
        input_Engagement
    ]],
    columns= [
        "Acquisition_Cost",     
        "Clicks",               
        "Impressions",          
        "Engagement_Score"      
    ]
)

# scale the input using the same Scaler 
input_scaler = scaler.transform(input_df)

# ---------------------------
# Predict ROI
# ---------------------------

if st.button("Predict ROI") :
    predicted_ROI = ridge_model.predict(input_scaler)[0]
    st.success(f"Predicted ROI : {predicted_ROI:.2f}")


st.caption(
    "Note: Predictions are based on a simple regression model and synthetic data. "
    "Results should be interpreted directionally, not as exact forecasts."
)

# -----------------------------
# Data preview
# -----------------------------
# st.write(df.head(10))