"""
AdventureWorks Predictive Analytics Dashboard
===========================================
Streamlit web application for AdventureWorks ML models.

This app provides interactive interfaces for:
- Customer Lifetime Value prediction
- Customer Segmentation analysis
- Customer Churn prediction
- Sales Forecasting

Usage: streamlit run app.py
"""

import streamlit as st
import pandas as pd
import numpy as np
import pickle
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import os

# Page configuration
st.set_page_config(
    page_title="AdventureWorks Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

@st.cache_resource
def load_models():
    """Load all trained models and preprocessors"""
    models = {}
    
    try:
        # Check if models directory exists
        if not os.path.exists('models'):
            st.error("❌ Models directory not found. Please run 'python build_models.py' first!")
            st.stop()
        
        # Load CLV model
        with open('models/clv_model.pkl', 'rb') as f:
            models['clv_model'] = pickle.load(f)
        with open('models/clv_scaler.pkl', 'rb') as f:
            models['clv_scaler'] = pickle.load(f)
        
        # Load segmentation model
        with open('models/segmentation_model.pkl', 'rb') as f:
            models['segmentation_model'] = pickle.load(f)
        with open('models/segmentation_scaler.pkl', 'rb') as f:
            models['segmentation_scaler'] = pickle.load(f)
        
        # Load churn model
        with open('models/churn_model.pkl', 'rb') as f:
            models['churn_model'] = pickle.load(f)
        with open('models/churn_scaler.pkl', 'rb') as f:
            models['churn_scaler'] = pickle.load(f)
        
        # Load sales forecast model
        with open('models/sales_forecast_model.pkl', 'rb') as f:
            models['sales_forecast_model'] = pickle.load(f)
        
        # Load metadata
        with open('models/model_metadata.pkl', 'rb') as f:
            models['metadata'] = pickle.load(f)
        
        return models
    
    except FileNotFoundError as e:
        st.error(f"❌ Model file not found: {e}")
        st.error("Please run 'python build_models.py' first to train the models!")
        st.stop()
    except Exception as e:
        st.error(f"❌ Error loading models: {e}")
        st.stop()

def show_dashboard_overview(models):
    """Display dashboard overview with model performance"""
    st.header("📊 Dashboard Overview")
    
    col1, col2, col3, col4 = st.columns(4)
    
    perf = models['metadata']['model_performance']
    
    with col1:
        st.metric(
            label="💰 CLV Model R²", 
            value=f"{perf['clv']['r2']:.3f}",
            help="Coefficient of determination for Customer Lifetime Value prediction"
        )
    
    with col2:
        st.metric(
            label="⚠️ Churn Accuracy", 
            value=f"{perf['churn']['accuracy']:.3f}",
            help="Classification accuracy for churn prediction"
        )
    
    with col3:
        st.metric(
            label="📈 Sales Forecast R²", 
            value=f"{perf['forecast']['r2']:.3f}",
            help="Coefficient of determination for sales forecasting"
        )
    
    with col4:
        st.metric(
            label="📁 Total Models", 
            value="4",
            help="Number of trained ML models available"
        )
    
    # Training information
    training_date = models['metadata'].get('training_date', 'Unknown')
    st.info(f"🕒 Models trained on: {training_date}")
    
    # Available features
    st.subheader("🚀 Available Predictions")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        **💰 Customer Lifetime Value**
        - Predict future customer worth
        - Based on demographics and purchase history
        - Helps prioritize high-value customers
        
        **👥 Customer Segmentation**
        - Identify customer groups automatically
        - 5 distinct segments: Low Value to Premium
        - Enables targeted marketing strategies
        """)
    
    with col2:
        st.markdown("""
        **⚠️ Churn Prediction**
        - Identify at-risk customers
        - Probability-based risk assessment
        - Enables proactive retention efforts
        
        **📈 Sales Forecasting**
        - Predict future sales trends
        - Time-series based predictions
        - Supports inventory and planning decisions
        """)

def show_clv_prediction(models):
    """Customer Lifetime Value prediction interface"""
    st.header("💰 Customer Lifetime Value Prediction")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.subheader("Customer Information")
        
        # Input fields
        annual_income = st.number_input(
            "Annual Income ($)", 
            min_value=0, max_value=200000, value=50000, step=5000,
            help="Customer's reported annual income"
        )
        
        total_children = st.number_input(
            "Number of Children", 
            min_value=0, max_value=10, value=1,
            help="Number of children in household"
        )
        
        age = st.number_input(
            "Age", 
            min_value=18, max_value=100, value=35,
            help="Customer's age in years"
        )
        
        gender = st.selectbox(
            "Gender", 
            ["Male", "Female"],
            help="Customer's gender"
        )
        
        marital_status = st.selectbox(
            "Marital Status", 
            ["Married", "Single"],
            help="Customer's marital status"
        )
        
        education = st.selectbox(
            "Education Level", 
            ["High School", "Bachelors", "Graduate Degree"],
            help="Highest education level completed"
        )
        
        total_orders = st.number_input(
            "Historical Orders", 
            min_value=0, max_value=100, value=5,
            help="Total number of orders placed historically"
        )
        
        total_quantity = st.number_input(
            "Total Items Purchased", 
            min_value=0, max_value=1000, value=25,
            help="Total quantity of items purchased"
        )
        
        avg_order_size = st.number_input(
            "Average Order Size", 
            min_value=0.0, max_value=50.0, value=5.0,
            help="Average number of items per order"
        )
        
        lifespan_days = st.number_input(
            "Customer Lifespan (days)", 
            min_value=0, max_value=3650, value=365,
            help="Number of days as an active customer"
        )
        
        predict_button = st.button("🔮 Predict CLV", type="primary")
    
    with col2:
        if predict_button:
            # Prepare features
            features = np.array([[
                annual_income, total_children, age, 
                1 if gender == "Male" else 0,
                1 if marital_status == "Married" else 0, 
                2 if education == "Bachelors" else (3 if education == "Graduate Degree" else 1),
                total_orders, total_quantity, avg_order_size, lifespan_days
            ]])
            
            # Scale and predict
            features_scaled = models['clv_scaler'].transform(features)
            clv_prediction = models['clv_model'].predict(features_scaled)[0]
            
            st.subheader("🎯 CLV Prediction Results")
            st.success(f"**Predicted Customer Lifetime Value: ${clv_prediction:,.2f}**")
            
            # CLV category and recommendations
            if clv_prediction > 1000:
                category = "High Value Customer"
                color = "green"
                recommendations = [
                    "🎯 Priority customer service",
                    "💎 Exclusive offers and early access",
                    "🎁 Personalized premium products",
                    "📞 Dedicated account management"
                ]
            elif clv_prediction > 500:
                category = "Medium Value Customer"
                color = "orange" 
                recommendations = [
                    "📧 Regular email campaigns",
                    "🎯 Targeted product recommendations",
                    "💰 Loyalty program enrollment",
                    "📊 Purchase behavior analysis"
                ]
            else:
                category = "Low Value Customer"
                color = "red"
                recommendations = [
                    "🎁 Incentive campaigns to increase purchases",
                    "📚 Educational content about products",
                    "💸 Special discounts and promotions",
                    "🔄 Re-engagement campaigns"
                ]
            
            st.markdown(f"**Customer Category:** :{color}[{category}]")
            
            # Recommendations
            st.subheader("💡 Recommended Actions")
            for rec in recommendations:
                st.markdown(f"- {rec}")
            
            # CLV gauge chart
            fig = go.Figure(go.Indicator(
                mode = "gauge+number",
                value = clv_prediction,
                domain = {'x': [0, 1], 'y': [0, 1]},
                title = {'text': "Customer Lifetime Value ($)"},
                gauge = {
                    'axis': {'range': [None, 2000]},
                    'bar': {'color': color},
                    'steps': [
                        {'range': [0, 500], 'color': "lightgray"},
                        {'range': [500, 1000], 'color': "yellow"},
                        {'range': [1000, 2000], 'color': "lightgreen"}
                    ],
                    'threshold': {
                        'line': {'color': "red", 'width': 4},
                        'thickness': 0.75,
                        'value': 1500
                    }
                }
            ))
            fig.update_layout(height=400)
            st.plotly_chart(fig, use_container_width=True)

def show_customer_segmentation(models):
    """Customer segmentation analysis interface"""
    st.header("👥 Customer Segmentation Analysis")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.subheader("Customer Profile")
        
        annual_income = st.number_input("Annual Income ($)", min_value=0, max_value=200000, value=50000, key="seg_income")
        total_children = st.number_input("Number of Children", min_value=0, max_value=10, value=1, key="seg_children")
        age = st.number_input("Age", min_value=18, max_value=100, value=35, key="seg_age")
        total_orders = st.number_input("Total Orders", min_value=0, max_value=100, value=5, key="seg_orders")
        total_quantity = st.number_input("Total Quantity Purchased", min_value=0, max_value=1000, value=25, key="seg_quantity")
        avg_order_size = st.number_input("Average Order Size", min_value=0.0, max_value=50.0, value=5.0, key="seg_avg")
        recency_days = st.number_input("Days Since Last Order", min_value=0, max_value=1000, value=30, key="seg_recency")
        
        segment_button = st.button("🎯 Identify Segment", type="primary")
    
    with col2:
        if segment_button:
            # Prepare features
            features = np.array([[annual_income, total_children, age, total_orders, total_quantity, avg_order_size, recency_days]])
            
            # Scale and predict
            features_scaled = models['segmentation_scaler'].transform(features)
            segment = models['segmentation_model'].predict(features_scaled)[0]
            segment_name = models['metadata']['segment_mapping'][segment]
            
            st.subheader("🎯 Segmentation Results")
            st.success(f"**Customer Segment: {segment_name}**")
            
            # Segment characteristics and strategies
            segment_info = {
                'Low Value': {
                    'description': 'Infrequent buyers with low spend and high recency',
                    'characteristics': ['Low annual income', 'Few orders', 'Small order sizes'],
                    'strategies': ['Value-focused promotions', 'Basic product education', 'Win-back campaigns']
                },
                'Occasional': {
                    'description': 'Moderate buyers with average spend patterns',
                    'characteristics': ['Moderate income', 'Occasional purchases', 'Average order sizes'],
                    'strategies': ['Regular newsletters', 'Seasonal promotions', 'Product recommendations']
                },
                'Regular': {
                    'description': 'Consistent buyers with good engagement',
                    'characteristics': ['Good income', 'Regular orders', 'Consistent behavior'],
                    'strategies': ['Loyalty programs', 'Cross-selling', 'Preference tracking']
                },
                'High Value': {
                    'description': 'Frequent buyers with high spend and loyalty',
                    'characteristics': ['High income', 'Frequent orders', 'Large order sizes'],
                    'strategies': ['Premium services', 'Early access', 'VIP treatment']
                },
                'Premium': {
                    'description': 'Top-tier customers with highest lifetime value',
                    'characteristics': ['Very high income', 'Very frequent orders', 'Largest orders'],
                    'strategies': ['Dedicated support', 'Exclusive products', 'Personal shopping']
                }
            }
            
            info = segment_info.get(segment_name, {})
            
            if info:
                st.info(info['description'])
                
                col_char, col_strat = st.columns(2)
                
                with col_char:
                    st.subheader("📊 Characteristics")
                    for char in info.get('characteristics', []):
                        st.markdown(f"• {char}")
                
                with col_strat:
                    st.subheader("🎯 Marketing Strategies")
                    for strategy in info.get('strategies', []):
                        st.markdown(f"• {strategy}")
            
            # Segment distribution pie chart
            segments = list(models['metadata']['segment_mapping'].values())
            # Create mock distribution for visualization
            distribution = [20, 25, 30, 15, 10]  # Mock percentages
            
            fig = px.pie(
                values=distribution,
                names=segments,
                title="Customer Segment Distribution",
                color_discrete_sequence=px.colors.qualitative.Set3
            )
            fig.update_traces(textposition='inside', textinfo='percent+label')
            st.plotly_chart(fig, use_container_width=True)

def show_churn_prediction(models):
    """Customer churn prediction interface"""
    st.header("⚠️ Customer Churn Prediction")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.subheader("Customer Data")
        
        annual_income = st.number_input("Annual Income ($)", min_value=0, value=50000, key="churn_income")
        total_children = st.number_input("Number of Children", min_value=0, value=1, key="churn_children")
        age = st.number_input("Age", min_value=18, value=35, key="churn_age")
        gender = st.selectbox("Gender", ["Male", "Female"], key="churn_gender")
        marital_status = st.selectbox("Marital Status", ["Married", "Single"], key="churn_marital")
        education = st.selectbox("Education Level", ["High School", "Bachelors", "Graduate Degree"], key="churn_education")
        total_orders = st.number_input("Total Historical Orders", min_value=0, value=5, key="churn_orders")
        avg_order_size = st.number_input("Average Order Size", min_value=0.0, value=5.0, key="churn_avg")
        lifespan_days = st.number_input("Customer Lifespan (days)", min_value=0, value=365, key="churn_lifespan")
        recency_days = st.number_input("Days Since Last Order", min_value=0, value=30, key="churn_recency")
        
        churn_button = st.button("🔍 Predict Churn Risk", type="primary")
    
    with col2:
        if churn_button:
            # Prepare features
            features = np.array([[
                annual_income, total_children, age, 
                1 if gender == "Male" else 0,
                1 if marital_status == "Married" else 0, 
                2 if education == "Bachelors" else (3 if education == "Graduate Degree" else 1),
                total_orders, avg_order_size, lifespan_days, recency_days
            ]])
            
            # Scale and predict
            features_scaled = models['churn_scaler'].transform(features)
            churn_prob = models['churn_model'].predict_proba(features_scaled)[0][1]
            churn_prediction = models['churn_model'].predict(features_scaled)[0]
            
            st.subheader("🎯 Churn Prediction Results")
            
            if churn_prediction == 1 or churn_prob > 0.5:
                st.error(f"**🚨 High Churn Risk: {churn_prob:.1%} probability**")
                
                st.subheader("🚨 Immediate Actions Recommended")
                actions = [
                    "📞 Contact customer within 24 hours",
                    "💸 Offer personalized discount or incentive",
                    "🎁 Send exclusive retention offer",
                    "📋 Conduct satisfaction survey",
                    "🔄 Implement win-back campaign"
                ]
                
                for action in actions:
                    st.markdown(f"- {action}")
                    
            else:
                st.success(f"**✅ Low Churn Risk: {churn_prob:.1%} probability**")
                st.markdown("**Customer Status:** Likely to remain active")
                
                st.subheader("📈 Growth Opportunities")
                opportunities = [
                    "🎯 Cross-sell complementary products",
                    "⭐ Encourage product reviews and referrals",
                    "📧 Include in loyalty program",
                    "📊 Track for upsell opportunities"
                ]
                
                for opp in opportunities:
                    st.markdown(f"- {opp}")
            
            # Risk assessment breakdown
            risk_level = "High" if churn_prob > 0.7 else "Medium" if churn_prob > 0.3 else "Low"
            risk_color = "red" if churn_prob > 0.7 else "orange" if churn_prob > 0.3 else "green"
            
            st.markdown(f"**Risk Level:** :{risk_color}[{risk_level}]")
            
            # Probability gauge
            fig = go.Figure(go.Indicator(
                mode = "gauge+number",
                value = churn_prob * 100,
                domain = {'x': [0, 1], 'y': [0, 1]},
                title = {'text': "Churn Probability (%)"},
                gauge = {
                    'axis': {'range': [None, 100]},
                    'bar': {'color': risk_color},
                    'steps': [
                        {'range': [0, 30], 'color': "lightgreen"},
                        {'range': [30, 70], 'color': "yellow"},
                        {'range': [70, 100], 'color': "lightcoral"}
                    ],
                    'threshold': {
                        'line': {'color': "red", 'width': 4},
                        'thickness': 0.75,
                        'value': 80
                    }
                }
            ))
            fig.update_layout(height=400)
            st.plotly_chart(fig, use_container_width=True)

def show_sales_forecasting(models):
    """Sales forecasting interface"""
    st.header("📈 Sales Forecasting")
    
    st.subheader("📅 Forecast Parameters")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        month = st.selectbox("Month", range(1, 13), index=5, format_func=lambda x: f"{x:02d}")
    with col2:
        day = st.selectbox("Day", range(1, 32), index=14)
    with col3:
        dayofweek = st.selectbox("Day of Week", 
                                range(0, 7), index=2, 
                                format_func=lambda x: ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'][x])
    with col4:
        quarter = st.selectbox("Quarter", [1, 2, 3, 4], index=1)
    
    col5, col6 = st.columns(2)
    with col5:
        unique_customers = st.number_input("Expected Unique Customers", min_value=1, value=100, help="Number of unique customers expected to make purchases")
        unique_products = st.number_input("Expected Unique Products", min_value=1, value=50, help="Number of unique products expected to be sold")
    
    with col6:
        lag_1 = st.number_input("Previous Day Sales", min_value=0, value=150, help="Sales quantity from the previous day")
        lag_7 = st.number_input("Same Day Last Week Sales", min_value=0, value=140, help="Sales quantity from the same day last week")
    
    rolling_mean_7 = st.number_input("7-Day Average Sales", min_value=0, value=145, help="Average sales over the past 7 days")
    
    if st.button("🔮 Generate Forecast", type="primary"):
        # Prepare features
        features = np.array([[month, day, dayofweek, quarter, unique_customers, unique_products, lag_1, lag_7, rolling_mean_7]])
        
        # Predict
        forecast = models['sales_forecast_model'].predict(features)[0]
        
        st.success(f"**📊 Predicted Sales Quantity: {forecast:.0f} units**")
        
        # Forecast confidence and insights
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Forecasted Sales", f"{forecast:.0f} units")
        with col2:
            trend = "↗️ Increasing" if forecast > rolling_mean_7 else "↘️ Decreasing"
            st.metric("Trend vs 7-day avg", trend)
        with col3:
            variance = abs(forecast - rolling_mean_7) / rolling_mean_7 * 100
            st.metric("Variance from avg", f"{variance:.1f}%")
        
        # Business insights
        st.subheader("💡 Business Insights")
        
        if forecast > rolling_mean_7 * 1.1:
            st.success("📈 **Above average sales expected** - Consider increasing inventory")
        elif forecast < rolling_mean_7 * 0.9:
            st.warning("📉 **Below average sales expected** - Plan promotional activities")
        else:
            st.info("➡️ **Normal sales expected** - Maintain current operations")
        
        # Create trend visualization
        fig = go.Figure()
        
        # Historical data (mock)
        days_back = 7
        historical_sales = [lag_7, 135, 142, 138, 141, 148, lag_1]
        dates = pd.date_range(end=pd.Timestamp.now(), periods=days_back)
        
        # Add forecast point
        forecast_date = pd.Timestamp.now() + timedelta(days=1)
        all_dates = list(dates) + [forecast_date]
        all_sales = historical_sales + [forecast]
        
        fig.add_trace(go.Scatter(
            x=dates,
            y=historical_sales,
            mode='lines+markers',
            name='Historical Sales',
            line=dict(color='blue', width=3),
            marker=dict(size=8)
        ))
        
        fig.add_trace(go.Scatter(
            x=[forecast_date],
            y=[forecast],
            mode='markers',
            name='Forecast',
            marker=dict(size=12, color='red', symbol='star')
        ))
        
        fig.update_layout(
            title='Sales Forecast Visualization',
            xaxis_title='Date',
            yaxis_title='Sales Quantity',
            showlegend=True,
            height=400
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        # Additional recommendations
        st.subheader("🎯 Operational Recommendations")
        
        if month in [11, 12]:  # Holiday season
            st.markdown("🎄 **Holiday Season**: Increase inventory by 20-30%")
        elif month in [6, 7, 8]:  # Summer
            st.markdown("☀️ **Summer Season**: Focus on seasonal products")
        
        if dayofweek in [0, 6]:  # Monday or Sunday
            st.markdown("📅 **Weekend**: Consider extended hours or special promotions")
        
        if unique_customers > 120:
            st.markdown("👥 **High Customer Traffic**: Ensure adequate staffing")

def main():
    """Main application function"""
    # Custom CSS
    st.markdown("""
    <style>
    .main-header {
        text-align: center;
        padding: 2rem 0;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        margin: -1rem -1rem 2rem -1rem;
        border-radius: 10px;
    }
    .metric-card {
        background: white;
        padding: 1rem;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    </style>
    """, unsafe_allow_html=True)
    
    # Main title
    st.markdown("""
    <div class="main-header">
        <h1>🚀 AdventureWorks Predictive Analytics</h1>
        <p>Comprehensive ML-powered business insights and predictions</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Load models
    try:
        models = load_models()
        st.sidebar.success("✅ All models loaded successfully!")
    except Exception as e:
        st.error(f"Failed to load models: {e}")
        return
    
    # Sidebar navigation
    st.sidebar.title("🧭 Navigation")
    page = st.sidebar.selectbox("Choose Analysis", [
        "📊 Dashboard Overview",
        "💰 Customer Lifetime Value",
        "👥 Customer Segmentation", 
        "⚠️ Churn Prediction",
        "📈 Sales Forecasting"
    ])
    
    # Display selected page
    if page == "📊 Dashboard Overview":
        show_dashboard_overview(models)
    elif page == "💰 Customer Lifetime Value":
        show_clv_prediction(models)
    elif page == "👥 Customer Segmentation":
        show_customer_segmentation(models)
    elif page == "⚠️ Churn Prediction":
        show_churn_prediction(models)
    elif page == "📈 Sales Forecasting":
        show_sales_forecasting(models)
    
    # Sidebar footer
    st.sidebar.markdown("---")
    st.sidebar.markdown("""
    ### 📈 Model Info
    - **CLV**: Random Forest Regression
    - **Segmentation**: K-Means Clustering
    - **Churn**: Random Forest Classification
    - **Forecasting**: Random Forest Regression
    
    ### 🔗 Quick Actions
    - Retrain models: `python build_models.py`
    - Update data: Check database connection
    - Deploy: Use Docker or cloud platforms
    """)

if __name__ == "__main__":
    main()
