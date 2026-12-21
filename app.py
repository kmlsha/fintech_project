import asyncio
import numpy as np
import pandas as pd
import streamlit as st
import plotly.express as px

from src.models.base import common_runner


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Fintech Churn Prediction",
    page_icon="🎯",
    layout="wide"
)


# =========================================================
# MODEL CONFIGURATION
# =========================================================

MODEL_NAMES = {
    "Logistic Regression": "logistic_regression",
    "Random Forest": "random_forest",
    "Extra Trees Classifier": "extra_tree_classifier",
}


# =========================================================
# SESSION STATE
# =========================================================

if "model_results" not in st.session_state:
    st.session_state.model_results = None

if "single_model_results" not in st.session_state:
    st.session_state.single_model_results = {}


# =========================================================
# HELPER FUNCTIONS
# =========================================================

def run_model(model_name):

    try:
        with st.spinner(f"Running {model_name}..."):
            return asyncio.run(common_runner(model_name))

    except Exception as e:
        st.error(f"Model execution failed: {e}")
        return None


def show_metrics(metrics):

    st.subheader("📊 Model Performance")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Accuracy",
        f"{metrics['accuracy_percentage']:.2f}%"
    )

    col2.metric(
        "Precision",
        f"{metrics['precision']:.4f}"
    )

    col3.metric(
        "Recall",
        f"{metrics['recall']:.4f}"
    )

    col4, col5, col6 = st.columns(3)

    col4.metric(
        "F1-Score",
        f"{metrics['f1_score']:.4f}"
    )

    col5.metric(
        "ROC-AUC",
        f"{metrics['roc_auc']:.4f}"
    )

    col6.metric(
        "PR-AUC",
        f"{metrics['pr_auc']:.4f}"
    )


def create_performance_dataframe(result):

    return pd.DataFrame(result).T


def create_risk_dataframe(result):

    return pd.DataFrame({
        model: values["risk_buckets"]
        for model, values in result.items()
    }).fillna(0).astype(int)


# =========================================================
# SIDEBAR NAVIGATION
# =========================================================

st.sidebar.title("🎯 Fintech Analytics")

page = st.sidebar.radio(
    "Select Page",
    [
        "Home",
        "Logistic Regression",
        "Random Forest",
        "Extra Trees Classifier",
        "Model Comparison and Churn Prediction",
    ]
)

st.sidebar.divider()

st.sidebar.info(
    "Fintech Customer Churn Prediction\n\n"
    "Machine Learning Analytics Dashboard"
)


# =========================================================
# HOME PAGE
# =========================================================

st.title("🎯 Fintech Customer Churn Prediction")

st.divider()

if page == "Home":

    st.header("🏠 Home Dashboard - Welcome to Fintech Churn Prediction!")

    st.markdown("""
    ### Project Overview
    This application predicts which savings customers are likely to churn within the next 90 days based on historical dormancy patterns, using three machine learning classification algorithms

    **Machine Learning Models:**

    - 📈 Logistic Regression
    - 🌳 Random Forest
    - 🌲 Extra Trees Classifier
    """)

# =========================================================
# INDIVIDUAL MODEL PAGES
# =========================================================

elif page in MODEL_NAMES:

    st.header(f"🤖 {page}")

    backend_name = MODEL_NAMES[page]

    if st.button(
        f"Train {page}",
        use_container_width=True
    ):

        result = run_model(backend_name)

        if result is not None:

            metrics = result.get(backend_name)

            if metrics is not None:

                st.session_state.single_model_results[
                    backend_name
                ] = metrics

                st.success("Model training completed!")

            else:

                st.error(
                    f"Expected model key '{backend_name}' "
                    "was not found in the returned results."
                )

    # Display retained results

    metrics = st.session_state.single_model_results.get(
        backend_name
    )

    if metrics is not None:

        show_metrics(metrics)

        with st.expander("View Raw Results"):

            st.json(metrics)


# =========================================================
# MODEL COMPARISON PAGE
# =========================================================

elif page == "Model Comparison and Churn Prediction":

    st.header("📊 Model Comparison & Churn Prediction")

    st.write(
        "Compare all classification models across "
        "six evaluation metrics and customer risk categories. "
        "We use 800,000 customers for training and 200,000 for testing (80/20 split)."
    )

    st.divider()

    # -----------------------------------------------------
    # TRAIN ALL MODELS
    # -----------------------------------------------------

    if st.button(
        "🚀 Train All Models",
        use_container_width=True
    ):

        result = run_model("all")

        if result is not None:

            valid_models = [
                model for model in MODEL_NAMES.values()
                if model in result
            ]

            if not valid_models:

                st.error("No valid model results were returned.")

            else:

                st.session_state.model_results = {
                    model: result[model]
                    for model in valid_models
                }

                st.success("All models completed successfully!")

    # -----------------------------------------------------
    # LOAD STORED RESULTS
    # -----------------------------------------------------

    result = st.session_state.model_results

    if result is not None:

        df = create_performance_dataframe(result)

        # -------------------------------------------------
        # PERFORMANCE TABLE
        # -------------------------------------------------

        st.subheader("📋 Performance Table")

        display_df = df[[
            "accuracy_percentage",
            "precision",
            "recall",
            "f1_score",
            "roc_auc",
            "pr_auc"
        ]]

        st.dataframe(
            display_df.style
            .highlight_max(
                axis=0,
                props="background-color: #6ab46f; color: #ffffff; font-weight: bold;"
            )
            .format({
                "accuracy_percentage": "{:.2f}%",
                "precision": "{:.4f}",
                "recall": "{:.4f}",
                "f1_score": "{:.4f}",
                "roc_auc": "{:.4f}",
                "pr_auc": "{:.4f}",
            }),
            use_container_width=True
        )

        st.divider()

        # -------------------------------------------------
        # RISK BUCKET DISTRIBUTION
        # -------------------------------------------------

        st.subheader("🚦 Risk Buckets Distribution")

        risk_data = create_risk_dataframe(result)

        # Risk summary table

        st.subheader("Risk Bucket")

        st.dataframe(risk_data.T, use_container_width=True)

        st.divider()

        # -------------------------------------------------
        # BAR DISTRIBUTION
        # -------------------------------------------------
        st.subheader("Evaluation matrix - Bar chart Distribution")
    
        result = st.session_state.model_results

        data = create_performance_dataframe(result)

        df = pd.DataFrame(data).reset_index().rename(columns={
            "index": "Model",
            "accuracy_percentage": "Accuracy",
            "precision": "Precision",
            "recall": "Recall",
            "f1_score": "F1 Score",
            "roc_auc": "ROC AUC",
            "pr_auc": "PR AUC",
        })

        model_display_names = {
            "logistic_regression": "Logistic Regression",
            "random_forest": "Random Forest",
            "extra_tree_classifier": "Extra Trees Classifier",
        }
        df["Model"] = df["Model"].map(model_display_names).fillna(df["Model"])

        # Accuracy comparison
        st.subheader("1. Accuracy Comparison")

        fig1 = px.bar(
            df,
            x="Model",
            y="Accuracy",
            color="Model",
            text="Accuracy",
            title="Model Accuracy Comparison"
        )

        fig1.update_traces(texttemplate="%{text:.2f}%")
        st.plotly_chart(fig1, use_container_width=True)

        # Precision, Recall and F1 Score
        st.subheader("2. Precision, Recall and F1 Score")

        performance_df = df.melt(
            id_vars="Model",
            value_vars=["Precision", "Recall", "F1 Score"],
            var_name="Metric",
            value_name="Score"
        )

        fig2 = px.bar(
            performance_df,
            x="Model",
            y="Score",
            color="Metric",
            barmode="group",
            text_auto=".3f",
            title="Precision, Recall and F1 Score Comparison"
        )

        st.plotly_chart(fig2, use_container_width=True)

        # ROC AUC and PR AUC
        st.subheader("3. ROC-AUC and PR-AUC Comparison")

        auc_df = df.melt(
            id_vars="Model",
            value_vars=["ROC AUC", "PR AUC"],
            var_name="Metric",
            value_name="Score"
        )

        fig3 = px.bar(
            auc_df,
            x="Model",
            y="Score",
            color="Metric",
            barmode="group",
            text_auto=".3f",
            title="AUC Score Comparison"
        )

        st.plotly_chart(fig3, use_container_width=True)

        # Risk bucket data
        risk_data = risk_data.reset_index().rename(columns={
            "index": "Risk Level"
        })
        risk_data = risk_data.melt(
            id_vars="Risk Level",
            var_name="Model",
            value_name="Count"
        )
        risk_data["Model"] = risk_data["Model"].map(model_display_names).fillna(
            risk_data["Model"]
        )

        st.subheader("4. Risk Bucket Distribution")

        fig4 = px.bar(
            risk_data,
            x="Model",
            y="Count",
            color="Risk Level",
            barmode="group",
            text="Count",
            title="Risk Category Distribution Across Models",
            color_discrete_map={
                "Low Risk": "green",
                "Medium Risk": "orange",
                "High Risk": "red"
            }
        )

        st.plotly_chart(fig4, use_container_width=True)

        st.success("Model evaluation dashboard generated successfully!")

        st.divider()
        # -------------------------------------------------
        # RAW RESULTS
        # -------------------------------------------------

        with st.expander("View Raw Model Results"):

            st.json(result)

    else:

        st.info(
            "Click 'Train All Models' to generate "
            "the performance comparison dashboard."
        )


# =========================================================
# FOOTER
# =========================================================

st.divider()

st.caption(
    "Fintech Customer Churn Prediction | "
    "Machine Learning Analytics Dashboard"
)
