
import streamlit as st
import pandas as pd
import plotly.express as px

# -------------------------------
# 1. Page Configuration
# -------------------------------

st.set_page_config(
    page_title="Telco Customer Churn Dashboard",
    page_icon="📊",
    layout="wide"
)

# -------------------------------
# 2. Load Dataset
# -------------------------------

@st.cache_data
def load_data():
    df = pd.read_csv("Telco_Customer_Churn_Cleaned.csv")

    df["TotalCharges"] = pd.to_numeric(
        df["TotalCharges"], errors="coerce"
    ).fillna(0)

    if "ChurnStatus" not in df.columns:
        df["ChurnStatus"] = df["Churn"].map({"Yes": 1, "No": 0})

    if "TenureGroup" not in df.columns:
        df["TenureGroup"] = pd.cut(
            df["tenure"],
            bins=[-1, 12, 36, float("inf")],
            labels=["New Customer", "Medium-Term", "Long-Term"]
        )

    return df

df = load_data()

# -------------------------------
# 3. Dashboard Title
# -------------------------------

st.title("📊 Telco Customer Churn Analysis")
st.markdown(
    "An interactive dashboard to analyze customer churn "
    "and identify potential retention opportunities."
)

st.divider()

# -------------------------------
# 4. Sidebar Filters
# -------------------------------

st.sidebar.header("Filter Customers")

contracts = st.sidebar.multiselect(
    "Contract Type",
    options=sorted(df["Contract"].dropna().unique()),
    default=sorted(df["Contract"].dropna().unique())
)

internet = st.sidebar.multiselect(
    "Internet Service",
    options=sorted(df["InternetService"].dropna().unique()),
    default=sorted(df["InternetService"].dropna().unique())
)

payments = st.sidebar.multiselect(
    "Payment Method",
    options=sorted(df["PaymentMethod"].dropna().unique()),
    default=sorted(df["PaymentMethod"].dropna().unique())
)

# Apply filters
filtered_df = df[
    (df["Contract"].isin(contracts)) &
    (df["InternetService"].isin(internet)) &
    (df["PaymentMethod"].isin(payments))
].copy()

# -------------------------------
# 5. KPI Metrics
# -------------------------------

total_customers = len(filtered_df)
churned_customers = (filtered_df["Churn"] == "Yes").sum()
retained_customers = (filtered_df["Churn"] == "No").sum()

churn_rate = (
    churned_customers / total_customers * 100
    if total_customers > 0 else 0
)

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Customers", f"{total_customers:,}")
col2.metric("Churned Customers", f"{churned_customers:,}")
col3.metric("Retained Customers", f"{retained_customers:,}")
col4.metric("Churn Rate", f"{churn_rate:.2f}%")

st.divider()

# -------------------------------
# 6. Churn Distribution
# -------------------------------

st.subheader("Customer Churn Overview")

if total_customers > 0:

    col1, col2 = st.columns(2)

    with col1:
        churn_data = filtered_df["Churn"].value_counts().reset_index()
        churn_data.columns = ["Churn", "Customers"]

        fig = px.pie(
            churn_data,
            names="Churn",
            values="Customers",
            hole=0.5,
            title="Churn Distribution"
        )

        st.plotly_chart(fig, use_container_width=True)

    with col2:
        contract_data = (
            filtered_df.groupby("Contract", observed=False)
            .agg(
                Total=("Churn", "count"),
                Churned=("ChurnStatus", "sum")
            )
            .reset_index()
        )

        contract_data["Churn Rate"] = (
            contract_data["Churned"] /
            contract_data["Total"] * 100
        )

        fig = px.bar(
            contract_data,
            x="Contract",
            y="Churn Rate",
            text="Churn Rate",
            title="Churn Rate by Contract Type",
            color="Churn Rate"
        )

        fig.update_traces(texttemplate="%{text:.2f}%")
        st.plotly_chart(fig, use_container_width=True)

    # -------------------------------
    # 7. Internet Service Analysis
    # -------------------------------

    col1, col2 = st.columns(2)

    with col1:
        internet_data = (
            filtered_df.groupby("InternetService", observed=False)
            .agg(
                Total=("Churn", "count"),
                Churned=("ChurnStatus", "sum")
            )
            .reset_index()
        )

        internet_data["Churn Rate"] = (
            internet_data["Churned"] /
            internet_data["Total"] * 100
        )

        fig = px.bar(
            internet_data,
            x="InternetService",
            y="Churn Rate",
            title="Churn Rate by Internet Service",
            color="Churn Rate",
            text="Churn Rate"
        )

        fig.update_traces(texttemplate="%{text:.2f}%")
        st.plotly_chart(fig, use_container_width=True)

    # -------------------------------
    # 8. Payment Method Analysis
    # -------------------------------

    with col2:
        payment_data = (
            filtered_df.groupby("PaymentMethod", observed=False)
            .agg(
                Total=("Churn", "count"),
                Churned=("ChurnStatus", "sum")
            )
            .reset_index()
        )

        payment_data["Churn Rate"] = (
            payment_data["Churned"] /
            payment_data["Total"] * 100
        )

        fig = px.bar(
            payment_data,
            x="PaymentMethod",
            y="Churn Rate",
            title="Churn Rate by Payment Method",
            color="Churn Rate",
            text="Churn Rate"
        )

        fig.update_traces(
            texttemplate="%{text:.2f}%",
            textposition="outside"
        )

        st.plotly_chart(fig, use_container_width=True)

    # -------------------------------
    # 9. Tenure Analysis
    # -------------------------------

    tenure_data = (
        filtered_df.groupby("TenureGroup", observed=False)
        .agg(
            Total=("Churn", "count"),
            Churned=("ChurnStatus", "sum")
        )
        .reset_index()
    )

    tenure_data["Churn Rate"] = (
        tenure_data["Churned"] /
        tenure_data["Total"] * 100
    )

    fig = px.bar(
        tenure_data,
        x="TenureGroup",
        y="Churn Rate",
        title="Churn Rate by Customer Tenure",
        color="Churn Rate",
        text="Churn Rate"
    )

    fig.update_traces(texttemplate="%{text:.2f}%")
    st.plotly_chart(fig, use_container_width=True)

    # -------------------------------
    # 10. Risk Analysis
    # -------------------------------

    st.subheader("Customer Risk Analysis")

    risk_conditions = [
        (filtered_df["Contract"] == "Month-to-month").astype(int),
        (filtered_df["tenure"] <= 12).astype(int),
        (filtered_df["PaymentMethod"] == "Electronic check").astype(int),
        (filtered_df["InternetService"] == "Fiber optic").astype(int),
        (filtered_df["TechSupport"] == "No").astype(int)
    ]

    filtered_df["RiskScore"] = sum(risk_conditions)

    filtered_df["RiskLevel"] = pd.cut(
        filtered_df["RiskScore"],
        bins=[-1, 1, 3, 5],
        labels=["Low Risk", "Medium Risk", "High Risk"]
    )

    risk_data = (
        filtered_df.groupby("RiskLevel", observed=False)
        .agg(
            Total=("Churn", "count"),
            Churned=("ChurnStatus", "sum")
        )
        .reset_index()
    )

    risk_data["Churn Rate"] = (
        risk_data["Churned"] /
        risk_data["Total"].replace(0, pd.NA) * 100
    ).fillna(0)

    fig = px.bar(
        risk_data,
        x="RiskLevel",
        y="Churn Rate",
        color="RiskLevel",
        text="Churn Rate",
        title="Historical Churn Rate by Risk Category"
    )

    fig.update_traces(texttemplate="%{text:.2f}%")
    st.plotly_chart(fig, use_container_width=True)

    # -------------------------------
    # 11. Customer Data Table
    # -------------------------------

    st.subheader("Customer Data")

    st.dataframe(
        filtered_df[
            [
                "customerID",
                "Contract",
                "InternetService",
                "PaymentMethod",
                "tenure",
                "MonthlyCharges",
                "Churn",
                "RiskScore",
                "RiskLevel"
            ]
        ],
        use_container_width=True
    )

else:
    st.warning("No customers found. Please change your filters.")

# -------------------------------
# 12. Footer
# -------------------------------

st.divider()

st.caption(
    "Telco Customer Churn Analysis | Data Analytics Course Project"
)
