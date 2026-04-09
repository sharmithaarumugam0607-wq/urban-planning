import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime
import plotly.graph_objects as go
import plotly.express as px
from urban_planner import UrbanPlanner

# ============================================================================
# STREAMLIT PAGE CONFIGURATION
# ============================================================================

st.set_page_config(
    page_title="🏙️ AI Urban Planner",
    page_icon="🏗️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5em;
        color: #1f77b4;
        margin-bottom: 10px;
    }
    .sub-header {
        font-size: 1.2em;
        color: #555;
        margin-bottom: 20px;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid #1f77b4;
        margin: 10px 0;
    }
    .success-box {
        background-color: #d4edda;
        border: 1px solid #c3e6cb;
        color: #155724;
        padding: 15px;
        border-radius: 5px;
        margin: 10px 0;
    }
    .warning-box {
        background-color: #fff3cd;
        border: 1px solid #ffeaa7;
        color: #856404;
        padding: 15px;
        border-radius: 5px;
        margin: 10px 0;
    }
    </style>
""", unsafe_allow_html=True)

# ============================================================================
# SIDEBAR - INPUT SECTION
# ============================================================================

st.sidebar.markdown("## 🏘️ **City Planning Inputs**")
st.sidebar.markdown("---")

# Create input columns for better organization
col1, col2 = st.sidebar.columns([1, 1])

with col1:
    city_name = st.text_input(
        "🏙️ City Name",
        value="New Delhi",
        help="Enter the name of the city you want to plan"
    )

with col2:
    population = st.number_input(
        "👥 Population (millions)",
        min_value=0.1,
        max_value=50.0,
        value=5.0,
        step=0.5,
        help="Enter population in millions"
    )

# Traffic and Pollution
col3, col4 = st.sidebar.columns([1, 1])

with col3:
    traffic_level = st.selectbox(
        "🚗 Traffic Level",
        options=["Low", "Medium", "High"],
        index=1,
        help="Current traffic congestion level"
    )

with col4:
    pollution_level = st.selectbox(
        "💨 Pollution Level (AQI)",
        options=["Low (0-50)", "Moderate (50-100)", "High (100-200)", "Very High (200+)"],
        index=2,
        help="Air quality index range"
    )

# Land and Infrastructure
col5, col6 = st.sidebar.columns([1, 1])

with col5:
    land_area = st.number_input(
        "📍 Land Area (sq km)",
        min_value=10.0,
        max_value=5000.0,
        value=500.0,
        step=50.0,
        help="Total urban area in square kilometers"
    )

with col6:
    green_coverage = st.slider(
        "🌳 Current Green Coverage (%)",
        min_value=0,
        max_value=100,
        value=15,
        step=5,
        help="Percentage of land covered by parks and green spaces"
    )

# Infrastructure details
st.sidebar.markdown("### 📋 Infrastructure Details (Optional)")
infrastructure = st.sidebar.text_area(
    "Additional Infrastructure Info",
    value="- Metro system: 2 lines, 50 km\n- Bus network: 200 routes\n- Cycling infrastructure: Basic",
    height=100,
    help="Describe existing infrastructure, transit, utilities, etc."
)

st.sidebar.markdown("---")

# ============================================================================
# MAIN CONTENT AREA
# ============================================================================

st.markdown('<h1 class="main-header">🏗️ AI-Powered Urban Planning System</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Generate sustainable and livable city development proposals</p>', unsafe_allow_html=True)

# Create two columns for layout
col_input, col_info = st.columns([2, 1])

with col_info:
    st.markdown("### 📊 Quick Info")
    st.metric("Population Density", f"{population / (land_area/100):.1f} per sq km")
    st.metric("City Area", f"{land_area:.0f} sq km")
    st.metric("Green Coverage", f"{green_coverage}%")

# ============================================================================
# ANALYSIS AND REPORT GENERATION
# ============================================================================

if st.sidebar.button("🚀 Generate Planning Report", key="generate_btn", use_container_width=True):
    
    # Show loading spinner
    with st.spinner("🔍 Analyzing city metrics and generating recommendations..."):
        
        # Initialize Urban Planner
        planner = UrbanPlanner(
            city_name=city_name,
            population=population,
            traffic_level=traffic_level,
            pollution_level=pollution_level,
            land_area=land_area,
            green_coverage=green_coverage,
            infrastructure=infrastructure
        )
        
        # Generate analysis
        analysis = planner.analyze()
        
        # Display Report Header
        st.success(f"✅ Planning Report Generated for **{city_name}**")
        st.markdown(f"*Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*")
        
        # ====================================================================
        # TAB LAYOUT FOR ORGANIZED DISPLAY
        # ====================================================================
        
        tab1, tab2, tab3, tab4, tab5 = st.tabs([
            "📈 Overview", 
            "🚗 Traffic Solutions", 
            "🌱 Green Spaces", 
            "🏗️ Infrastructure", 
            "♻️ Sustainability"
        ])
        
        # ====================================================================
        # TAB 1: OVERVIEW
        # ====================================================================
        with tab1:
            st.markdown("### 📊 City Assessment Overview")
            
            # Metrics row
            metric_cols = st.columns(4)
            
            with metric_cols[0]:
                st.metric(
                    "Sustainability Score",
                    f"{analysis['sustainability_score']}/100",
                    delta=f"+{analysis['sustainability_score'] - green_coverage:.0f}%" if analysis['sustainability_score'] > green_coverage else None
                )
            
            with metric_cols[1]:
                st.metric(
                    "Livability Index",
                    f"{analysis['livability_index']}/100"
                )
            
            with metric_cols[2]:
                st.metric(
                    "Green Space Deficit",
                    f"{analysis['green_space_deficit']:.1f}%"
                )
            
            with metric_cols[3]:
                st.metric(
                    "Transport Need",
                    f"{analysis['transport_capacity_needed']:.0f}K capacity"
                )
            
            # Current Status
            st.markdown("### 🔍 Current Status Analysis")
            
            status_cols = st.columns(2)
            
            with status_cols[0]:
                st.markdown('<div class="metric-card"><b>🚗 Traffic Situation</b><br>', unsafe_allow_html=True)
                st.write(analysis['traffic_analysis'])
                st.markdown('</div>', unsafe_allow_html=True)
            
            with status_cols[1]:
                st.markdown('<div class="metric-card"><b>💨 Air Quality</b><br>', unsafe_allow_html=True)
                st.write(analysis['pollution_analysis'])
                st.markdown('</div>', unsafe_allow_html=True)
            
            # Visualization: Sustainability Metrics
            st.markdown("### 📊 Key Metrics Comparison")
            
            metrics_data = {
                'Metric': ['Current Green', 'Target Green', 'Livability', 'Sustainability', 'Transport Ready'],
                'Score': [
                    green_coverage,
                    analysis['target_green_percentage'],
                    analysis['livability_index'],
                    analysis['sustainability_score'],
                    analysis['transport_readiness'] * 10
                ]
            }
            
            fig_metrics = go.Figure(data=[
                go.Bar(
                    x=metrics_data['Metric'],
                    y=metrics_data['Score'],
                    marker_color=['#ff6b6b', '#51cf66', '#4ecdc4', '#45b7d1', '#96ceb4'],
                    text=metrics_data['Score'],
                    textposition='auto',
                )
            ])
            
            fig_metrics.update_layout(
                title="Current City Metrics",
                yaxis_title="Score (%)",
                height=400,
                showlegend=False,
                hovermode='x unified'
            )
            
            st.plotly_chart(fig_metrics, use_container_width=True)
        
        # ====================================================================
        # TAB 2: TRAFFIC SOLUTIONS
        # ====================================================================
        with tab2:
            st.markdown("### 🚗 Traffic Flow Optimization Strategy")
            
            traffic_cols = st.columns(2)
            
            with traffic_cols[0]:
                st.markdown('<div class="metric-card">', unsafe_allow_html=True)
                st.write(f"**Current Level:** {traffic_level}")
                st.write(f"**Recommended Action Priority:** HIGH")
                st.markdown('</div>', unsafe_allow_html=True)
            
            with traffic_cols[1]:
                st.markdown('<div class="metric-card">', unsafe_allow_html=True)
                st.write(f"**Public Transport Capacity Needed:** {analysis['transport_capacity_needed']:.0f}K persons/day")
                st.write(f"**Estimated Investment:** ${analysis['infrastructure_investment']:.1f}M")
                st.markdown('</div>', unsafe_allow_html=True)
            
            st.markdown("#### 🎯 Recommended Solutions")
            
            recommendations = analysis['traffic_recommendations']
            for i, rec in enumerate(recommendations, 1):
                st.markdown(f"**{i}. {rec['title']}**")
                st.write(f"   {rec['description']}")
                st.progress(rec['priority'] / 10, text=f"Priority: {rec['priority']}/10")
                st.markdown("---")
            
            # Traffic Improvement Timeline
            st.markdown("#### 📅 Implementation Timeline")
            
            timeline_data = {
                'Phase': ['Phase 1\n(0-6 months)', 'Phase 2\n(6-18 months)', 'Phase 3\n(18-36 months)'],
                'Completion': [30, 70, 100],
                'Cost': [analysis['infrastructure_investment']*0.2, analysis['infrastructure_investment']*0.5, analysis['infrastructure_investment']*0.3]
            }
            
            fig_timeline = go.Figure()
            fig_timeline.add_trace(go.Bar(
                x=timeline_data['Phase'],
                y=timeline_data['Completion'],
                name='Completion %',
                marker_color='#4ecdc4'
            ))
            
            fig_timeline.update_layout(
                title="Traffic Solution Implementation Timeline",
                yaxis_title="Completion %",
                height=350,
                showlegend=False
            )
            
            st.plotly_chart(fig_timeline, use_container_width=True)
        
        # ====================================================================
        # TAB 3: GREEN SPACES
        # ====================================================================
        with tab3:
            st.markdown("### 🌱 Green Space & Environmental Planning")
            
            green_cols = st.columns(2)
            
            with green_cols[0]:
                st.markdown('<div class="metric-card">', unsafe_allow_html=True)
                st.write(f"**Current Green Coverage:** {green_coverage}%")
                st.write(f"**Target Coverage:** {analysis['target_green_percentage']}%")
                st.write(f"**Gap to Fill:** {analysis['green_space_deficit']:.1f}%")
                st.markdown('</div>', unsafe_allow_html=True)
            
            with green_cols[1]:
                st.markdown('<div class="metric-card">', unsafe_allow_html=True)
                st.write(f"**Additional Parks Needed:** {analysis['parks_needed']}")
                st.write(f"**Trees to Plant:** {analysis['trees_to_plant']:.0f}")
                st.write(f"**Area to Develop:** {analysis['green_area_needed']:.1f} sq km")
                st.markdown('</div>', unsafe_allow_html=True)
            
            # Green Space Breakdown
            st.markdown("#### 🏞️ Green Space Distribution")
            
            green_breakdown = {
                'Type': ['Urban Parks', 'Community Gardens', 'Tree Canopy', 'Water Bodies', 'Green Roofs'],
                'Area (%)': [4, 2, 5, 2, 2]
            }
            
            fig_green = go.Figure(data=[
                go.Pie(
                    labels=green_breakdown['Type'],
                    values=green_breakdown['Area (%)'],
                    hole=0.3,
                    marker_colors=['#51cf66', '#74c0fc', '#94d82d', '#4ecdc4', '#96ceb4']
                )
            ])
            
            fig_green.update_layout(
                title="Recommended Green Space Distribution",
                height=400,
                showlegend=True
            )
            
            st.plotly_chart(fig_green, use_container_width=True)
            
            # Eco-zone details
            st.markdown("#### 🌿 Proposed Eco-Zones")
            
            eco_zones = analysis['eco_zones']
            for zone in eco_zones:
                st.markdown(f"**🌳 {zone['name']}**")
                st.write(f"Area: {zone['area']:.1f} sq km | Trees: {zone['trees']:,} | Benefits: {', '.join(zone['benefits'])}")
                st.markdown("---")
        
        # ====================================================================
        # TAB 4: INFRASTRUCTURE DEVELOPMENT
        # ====================================================================
        with tab4:
            st.markdown("### 🏗️ Infrastructure Development Plan")
            
            infra_cols = st.columns(3)
            
            with infra_cols[0]:
                st.markdown('<div class="metric-card">', unsafe_allow_html=True)
                st.write(f"**Total Investment:** ${analysis['infrastructure_investment']:.1f}M")
                st.markdown('</div>', unsafe_allow_html=True)
            
            with infra_cols[1]:
                st.markdown('<div class="metric-card">', unsafe_allow_html=True)
                st.write(f"**Road Network:** {analysis['road_network_km']:.0f} km")
                st.markdown('</div>', unsafe_allow_html=True)
            
            with infra_cols[2]:
                st.markdown('<div class="metric-card">', unsafe_allow_html=True)
                st.write(f"**Public Transit:** {analysis['transit_lines']:.0f} lines")
                st.markdown('</div>', unsafe_allow_html=True)
            
            # Infrastructure Requirements
            st.markdown("#### 🔨 Infrastructure Requirements")
            
            infrastructure_items = analysis['infrastructure_requirements']
            
            infra_df = pd.DataFrame(infrastructure_items)
            st.dataframe(
                infra_df,
                use_container_width=True,
                hide_index=True,
                column_config={
                    "Item": st.column_config.TextColumn("🏗️ Item"),
                    "Quantity": st.column_config.NumberColumn("📊 Quantity"),
                    "Unit": st.column_config.TextColumn("📐 Unit"),
                    "Cost": st.column_config.TextColumn("💰 Estimated Cost")
                }
            )
            
            # Investment Breakdown
            st.markdown("#### 💰 Budget Allocation")
            
            budget_data = {
                'Category': ['Public Transport', 'Roads', 'Green Spaces', 'Utilities', 'Smart City Tech'],
                'Budget (%)': [30, 25, 20, 15, 10]
            }
            
            fig_budget = go.Figure(data=[
                go.Bar(
                    x=budget_data['Category'],
                    y=budget_data['Budget (%)'],
                    marker_color=['#4ecdc4', '#ff6b6b', '#51cf66', '#ffd93d', '#6c5ce7'],
                    text=budget_data['Budget (%)'],
                    textposition='auto'
                )
            ])
            
            fig_budget.update_layout(
                title="Infrastructure Investment Breakdown",
                yaxis_title="Budget %",
                height=400,
                showlegend=False
            )
            
            st.plotly_chart(fig_budget, use_container_width=True)
        
        # ====================================================================
        # TAB 5: SUSTAINABILITY IMPROVEMENTS
        # ====================================================================
        with tab5:
            st.markdown("### ♻️ Sustainability & Climate Action Plan")
            
            sust_cols = st.columns(2)
            
            with sust_cols[0]:
                st.markdown('<div class="success-box">', unsafe_allow_html=True)
                st.write(f"**CO2 Reduction Target:** {analysis['co2_reduction']:.0f}% by 2030")
                st.write(f"**Annual Carbon Savings:** {analysis['annual_carbon_savings']:.0f} tons")
                st.markdown('</div>', unsafe_allow_html=True)
            
            with sust_cols[1]:
                st.markdown('<div class="success-box">', unsafe_allow_html=True)
                st.write(f"**Energy Efficiency:** {analysis['energy_efficiency_improvement']:.0f}% improvement")
                st.write(f"**Renewable Energy Target:** {analysis['renewable_energy_target']}%")
                st.markdown('</div>', unsafe_allow_html=True)
            
            # Sustainability Initiatives
            st.markdown("#### 🌍 Key Sustainability Initiatives")
            
            initiatives = analysis['sustainability_initiatives']
            for i, init in enumerate(initiatives, 1):
                col_init1, col_init2 = st.columns([3, 1])
                with col_init1:
                    st.markdown(f"**{i}. {init['name']}**")
                    st.write(init['description'])
                with col_init2:
                    st.metric("Impact", init['impact'])
                st.markdown("---")
            
            # Environmental Benefits
            st.markdown("#### 🌱 Environmental Impact (Annual)")
            
            benefits = {
                'Benefit': ['Tons CO2 Reduced', 'Trees Equivalent', 'Water Saved (ML)', 'Waste Diverted (%)'],
                'Value': [
                    analysis['annual_carbon_savings'],
                    analysis['trees_to_plant'] * 0.3,
                    analysis['water_saved_ml'],
                    analysis['waste_diversion_percent']
                ]
            }
            
            fig_benefits = go.Figure(data=[
                go.Bar(
                    x=benefits['Benefit'],
                    y=benefits['Value'],
                    marker_color=['#ff6b6b', '#51cf66', '#4ecdc4', '#ffd93d'],
                    text=benefits['Value'],
                    textposition='auto'
                )
            ])
            
            fig_benefits.update_layout(
                title="Annual Environmental Benefits",
                height=400,
                showlegend=False,
                yaxis_title="Impact Value"
            )
            
            st.plotly_chart(fig_benefits, use_container_width=True)
            
            # Community & Social Impact
            st.markdown("#### 👥 Community & Social Impact")
            
            social_impact = {
                'Impact': ['Jobs Created', 'Healthcare Access', 'Education Facilities', 'Community Centers'],
                'Numbers': ['15,000+', '95%', '250+', '100+']
            }
            
            impact_cols = st.columns(4)
            for i, (impact, number) in enumerate(zip(social_impact['Impact'], social_impact['Numbers'])):
                with impact_cols[i]:
                    st.metric(impact, number)
        
        # ====================================================================
        # DOWNLOAD SECTION
        # ====================================================================
        
        st.markdown("---")
        st.markdown("### 📥 Export & Download")
        
        # Generate detailed report text
        report_text = f"""
╔══════════════════════════════════════════════════════════════════════════════╗
║                    URBAN PLANNING REPORT: {city_name.upper()}                         ║
║                   AI-Powered Sustainability & Development Plan                ║
╚══════════════════════════════════════════════════════════════════════════════╝

Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

1. CITY OVERVIEW
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

City Name:                {city_name}
Population:               {population:.1f} Million
Urban Area:               {land_area:.0f} sq km
Population Density:       {(population / (land_area/100)):.1f} per sq km
Current Green Coverage:   {green_coverage}%

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

2. ASSESSMENT SCORES
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Sustainability Score:     {analysis['sustainability_score']}/100
Livability Index:         {analysis['livability_index']}/100
Current Status: {analysis['overall_assessment']}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

3. TRAFFIC SOLUTIONS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Current Traffic Level:    {traffic_level}
{analysis['traffic_analysis']}

Key Recommendations:
"""
        
        for i, rec in enumerate(analysis['traffic_recommendations'], 1):
            report_text += f"\n{i}. {rec['title']}\n   {rec['description']}\n"
        
        report_text += f"""
Public Transport Needed:  {analysis['transport_capacity_needed']:.0f}K persons/day
Investment Required:      ${analysis['infrastructure_investment']:.1f}M

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

4. GREEN SPACE & ENVIRONMENTAL PLAN
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Current Green Coverage:   {green_coverage}%
Target Green Coverage:    {analysis['target_green_percentage']}%
Gap to Address:           {analysis['green_space_deficit']:.1f}%

New Parks Needed:         {analysis['parks_needed']}
Trees to Plant:           {analysis['trees_to_plant']:.0f}
Area to Develop:          {analysis['green_area_needed']:.1f} sq km

Pollution Level Status:   {pollution_level}
{analysis['pollution_analysis']}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

5. INFRASTRUCTURE DEVELOPMENT
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Total Investment:         ${analysis['infrastructure_investment']:.1f}M
Road Network:             {analysis['road_network_km']:.0f} km
Public Transit Lines:     {analysis['transit_lines']:.0f} lines

Infrastructure Checklist:
"""
        
        for item in analysis['infrastructure_requirements']:
            report_text += f"\n  ✓ {item['Item']}: {item['Quantity']} {item['Unit']} ({item['Cost']})"
        
        report_text += f"""

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

6. SUSTAINABILITY TARGETS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

CO2 Reduction Target:     {analysis['co2_reduction']:.0f}% by 2030
Annual Carbon Savings:    {analysis['annual_carbon_savings']:.0f} tons
Energy Efficiency:        {analysis['energy_efficiency_improvement']:.0f}% improvement
Renewable Energy:         {analysis['renewable_energy_target']}% target

Key Initiatives:
"""
        
        for init in analysis['sustainability_initiatives']:
            report_text += f"\n  • {init['name']}: {init['description']}"
        
        report_text += f"""

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

7. COMMUNITY IMPACT ANALYSIS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Jobs Created:             15,000+
Healthcare Access:        95%
Education Facilities:     250+
Community Centers:        100+

Annual Environmental Benefits:
  • Trees Equivalent:      {analysis['trees_to_plant'] * 0.3:.0f}
  • Water Saved:           {analysis['water_saved_ml']:.0f} Million Liters
  • Waste Diverted:        {analysis['waste_diversion_percent']:.0f}%

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

8. IMPLEMENTATION TIMELINE
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Phase 1 (0-6 months):     Planning, Land Acquisition, 30% completion
Phase 2 (6-18 months):    Construction, 70% completion
Phase 3 (18-36 months):   Full Implementation, 100% completion

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

RECOMMENDATIONS SUMMARY:
• Focus on public transport infrastructure to reduce traffic
• Increase green spaces by {analysis['green_space_deficit']:.1f}% to meet international standards
• Invest in renewable energy and smart utilities
• Create community engagement programs for sustainability
• Monitor air quality and implement targeted pollution controls
• Develop mixed-use neighborhoods to reduce commute times

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Report prepared by: AI Urban Planning System
Status: READY FOR IMPLEMENTATION
        """
        
        # Download buttons
        col_down1, col_down2, col_down3 = st.columns(3)
        
        with col_down1:
            st.download_button(
                label="📄 Download Report (TXT)",
                data=report_text,
                file_name=f"{city_name}_urban_plan.txt",
                mime="text/plain",
                use_container_width=True
            )
        
        with col_down2:
            # Convert to CSV for data export
            csv_data = pd.DataFrame(analysis['infrastructure_requirements']).to_csv(index=False)
            st.download_button(
                label="📊 Export Data (CSV)",
                data=csv_data,
                file_name=f"{city_name}_infrastructure.csv",
                mime="text/csv",
                use_container_width=True
            )
        
        with col_down3:
            st.info("💡 Tip: Copy the text above or use the download buttons to save your report!")

# ============================================================================
# SIDEBAR FOOTER
# ============================================================================

st.sidebar.markdown("---")
st.sidebar.markdown("""
### 📚 About This Tool
**AI Urban Planner** uses intelligent algorithms to generate sustainable city development plans.

**Features:**
- 🎯 Automated analysis
- 📊 Real-time visualizations  
- 💚 Eco-friendly recommendations
- 📈 Scalable solutions

**Powered by:** Python • Streamlit • Data Science

*Made for hackathons & sustainability initiatives*
""")

st.sidebar.markdown("---")
st.sidebar.caption("🔧 AI Urban Planning System v1.0")
