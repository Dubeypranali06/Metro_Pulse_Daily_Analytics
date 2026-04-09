import streamlit as st

# Page Config
st.set_page_config(
    page_title="Metro Pulse Delhi",
    page_icon="🚇",
    layout="wide"
)

# Sidebar Navigation
st.sidebar.title("🚇 Metro Pulse Delhi")

page = st.sidebar.radio(
    "Navigation",
    ["Home", "Query"]
)

# ---------------- HOME PAGE ---------------- #

if page == "Home":

    st.title("🚇 Metro Pulse Delhi Analytics")
    
    st.markdown("### Smart Insights for Delhi Metro Operations")

    st.write("""
    This dashboard provides comprehensive insights into Delhi Metro operations,
    helping analyze passenger trends, revenue generation, station performance,
    and travel patterns.
    """)

    st.markdown("---")

    # Metrics Section
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Total Routes", "10")

    with col2:
        st.metric("Total Stations", "150")

    with col3:
        st.metric("Total Trips", "5000")

    with col4:
        st.metric("Total Passengers", "250K")

    st.markdown("---")

    st.subheader("📊 Analysis Available")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        ### 🚉 Route Analysis
        
        - Highest passenger routes  
        - Revenue by route  
        - Average fare per route  
        - Longest travel distance  
        """)

        st.markdown("""
        ### 🚏 Station Analysis
        
        - Most used stations  
        - Highest departures  
        - Top 10 stations  
        - Station pair analysis  
        """)

    with col2:
        st.markdown("""
        ### 💰 Revenue Analysis
        
        - Total revenue  
        - Average fare  
        - Revenue per km  
        - Ticket type revenue  
        """)

        st.markdown("""
        ### 👥 Passenger Analysis
        
        - Passenger distribution  
        - Peak passenger trips  
        - Passenger per station  
        - Travel patterns  
        """)

    st.markdown("---")

    st.info("Use the sidebar to navigate to Query Analysis")