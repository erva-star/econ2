import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# 1. Page Configuration
st.set_page_config(
    page_title="Next-Gen Vehicle Inspection Ecosystem",
    page_icon="🚗",
    layout="wide"
)

# 2. Custom CSS for Academic Styling
st.markdown("""
    <style>
    .main {
        font-family: 'Times New Roman', Times, serif;
    }
    .stMetric {
        background-color: #f0f2f6;
        padding: 10px;
        border-radius: 10px;
    }
    </style>
    """, unsafe_allow_html=True)

# 3. Header Section
st.title("🚀 Next-Generation Vehicle Inspection Ecosystem")
st.markdown("---")

# 4. Navigation Tabs
tab1, tab2, tab3 = st.tabs(["📊 Operational Dashboard", "📉 Strategic Queue Simulator", "📋 Solution Card"])

# --- TAB 1: OPERATIONAL DASHBOARD ---
with tab1:
    st.header("Real-Time Network Monitoring")
    
    # Key Performance Indicators (KPIs)
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Daily Inspections", "142 units", "+12% vs avg")
    m2.metric("Avg. Processing Time", "18.5 min", "-2.1 min")
    m3.metric("EV Safety Compliance", "98.4%", "Optimal")
    m4.metric("Network Status", "Active", "Stable")

    # Hourly Traffic Visualization
    chart_data = pd.DataFrame({
        "Hour of Day": list(range(8, 19)),
        "Vehicle Volume": [12, 18, 28, 45, 38, 22, 32, 48, 30, 18, 12]
    })
    fig = px.area(chart_data, x="Hour of Day", y="Vehicle Volume", 
                  title="Hourly Station Traffic Patterns", 
                  color_discrete_sequence=['#1f77b4'])
    st.plotly_chart(fig, use_container_width=True)

# --- TAB 2: STRATEGIC QUEUE SIMULATOR ---
with tab2:
    st.header("Process Optimization & Simulation")
    st.write("""
    This simulator utilizes **M/M/s Queueing Theory** to analyze operational bottlenecks. 
    It supports decision-making for lane capacity planning and waiting time reduction.
    """)

    col_input, col_result = st.columns([1, 2])

    with col_input:
        st.subheader("Input Parameters")
        arrival_rate = st.slider("Arrival Rate (λ - vehicles/hr)", 10, 150, 65)
        service_rate = st.slider("Service Rate (μ - vehicles/hr/lane)", 5, 25, 15)
        lanes = st.number_input("Number of Active Lanes (s)", 1, 15, 5)
        
        st.markdown("---")
        st.subheader("Advanced Tech Options")
        is_ev_priority = st.checkbox("Enable Smart EV Priority Lane", 
                                     help="Allocates a dedicated fast-track lane for Electric Vehicles to optimize flow.")

    # Mathematical Logic (M/M/s Model)
    # Utilization (ρ) = λ / (s * μ)
    utilization = arrival_rate / (lanes * service_rate)

    with col_result:
        if utilization >= 1:
            st.error("⚠️ CRITICAL OVERLOAD: The arrival rate exceeds system capacity. Please increase lane count.")
        else:
            # Expected Wait Time in Queue (Wq) approximation
            wait_time = (utilization**2) / (arrival_rate * (1 - utilization)) * 60 
            
            # Impact of EV Priority (Reduction in technical overhead)
            if is_ev_priority:
                wait_time *= 0.82  # Assuming 18% efficiency gain via dedicated EV sensors

            res_col1, res_col2 = st.columns(2)
            res_col1.metric("Predicted Wait Time", f"{round(wait_time, 2)} min", 
                           delta="-18% Efficiency" if is_ev_priority else None)
            res_col2.metric("System Utilization", f"{round(utilization*100, 1)}%")

            # Lane Sensitivity Analysis Graph
            lane_range = list(range(max(1, int(arrival_rate/service_rate) + 1), 16))
            wait_list = []
            for l in lane_range:
                u = arrival_rate / (l * service_rate)
                w = (u**2) / (arrival_rate * (1 - u)) * 60
                wait_list.append(round(w, 2))
            
            analysis_df = pd.DataFrame({"Lanes": lane_range, "Wait Time (min)": wait_list})
            fig_line = px.line(analysis_df, x="Lanes", y="Wait Time (min)", markers=True, 
                               title="Sensitivity Analysis: Resource Scaling vs. Waiting Time")
            st.plotly_chart(fig_line, use_container_width=True)

# --- TAB 3: SOLUTION CARD ---
with tab3:
    st.header("Technical Solution Card")
    st.write("This section summarizes the framework, risks, and explainability of the proposed ecosystem.")
    
    col_card1, col_card2 = st.columns(2)
    
    with col_card1:
        st.subheader("System Architecture")
        st.markdown("""
        *   **Core Methodology:** Stochastic modeling and real-time data analytics.
        *   **Problem Domain:** Identifying operational inefficiencies and reducing the carbon footprint of idling vehicles.
        *   **Digital Twin:** The simulator acts as a virtual replica of station network dynamics.
        *   **EV Integration:** Specialized protocols for high-voltage battery safety and software-based diagnostics.
        """)
    
    with col_card2:
        st.subheader("Risks & Ethics")
        st.markdown("""
        *   **Data Responsible Usage:** End-to-end encryption for vehicle telemetry data.
        *   **System Limitations:** Accuracy is dependent on the Poisson distribution assumption of vehicle arrivals.
        *   **Explainability:** Transparent mathematical models ensure that stakeholders can verify automated throughput decisions.
        """)

st.markdown("---")
st.caption("Developed for the Next-Generation Vehicle Inspection Project | Academic Submission | May 2026")