import streamlit as st
import pandas as pd
from datetime import datetime
import os
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from data_loader import DataLoader
from role_filter import RoleFilter
from query_parser import QueryParser

st.set_page_config(
    page_title="School Admin Panel",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        color: #1f77b4;
        text-align: center;
        font-size: 2.5rem;
        margin-bottom: 2rem;
        font-weight: bold;
    }
    .sidebar-header {
        color: #1f77b4;
        font-size: 1.5rem;
        font-weight: bold;
        margin-bottom: 1rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
    }
    .query-box {
        background-color: #f8f9fa;
        padding: 1rem;
        border-radius: 0.5rem;
        border: 1px solid #dee2e6;
    }
    .stDataFrame {
        border: 1px solid #dee2e6;
        border-radius: 0.5rem;
    }
</style>
""", unsafe_allow_html=True)

@st.cache_resource
def load_data():
    """Load data and initialize components"""
    try:
        data_loader = DataLoader()
        data = data_loader.get_data()
        
        if data.empty:
            st.error("Failed to load student data")
            return None, None, None, None
        
        role_filter = RoleFilter(data)
        query_parser = QueryParser()
        
        return data_loader, role_filter, query_parser, data
    except Exception as e:
        st.error(f"Error initializing application: {str(e)}")
        return None, None, None, None

def main():
    data_loader, role_filter, query_parser, data = load_data()
    if data_loader is None:
        st.stop()

    st.markdown('<h1 class="main-header">🎓 School Admin Panel</h1>', unsafe_allow_html=True)

    # Sidebar for admin login and role selection
    with st.sidebar:
        st.markdown('<div class="sidebar-header">🔐 Admin Login</div>', unsafe_allow_html=True)
        
        # Class selection
        available_classes = data_loader.get_unique_classes()
        selected_class = st.selectbox(
            "Select Your Class:",
            ["Select a class..."] + available_classes,
            key="admin_class"
        )
        
        # Region selection
        available_regions = data_loader.get_unique_regions()
        selected_region = st.selectbox(
            "Select Your Region:",
            ["Select a region..."] + available_regions,
            key="admin_region"
        )
        
        # Apply role filter
        if selected_class != "Select a class..." and selected_region != "Select a region...":
            role_filter.set_admin_role(selected_class, selected_region)
            admin_info = role_filter.get_admin_info()
            
            st.markdown('<div class="sidebar-header">👤 Admin Info</div>', unsafe_allow_html=True)
            st.info(f"**Class:** {admin_info['class']}\n\n**Region:** {admin_info['region']}\n\n**Records:** {admin_info['record_count']}")
            
            # Show role statistics
            stats = role_filter.get_role_statistics()
            if "error" not in stats:
                st.markdown('<div class="sidebar-header">📊 Statistics</div>', unsafe_allow_html=True)
                col1, col2 = st.columns(2)
                with col1:
                    st.metric("Total Students", stats['total_students'])
                    st.metric("Submitted", stats['submitted_count'])
                with col2:
                    st.metric("Not Submitted", stats['not_submitted_count'])
                    st.metric("Avg Score", stats['average_score'])
        
        # Data overview
        st.markdown('<div class="sidebar-header">📋 Data Overview</div>', unsafe_allow_html=True)
        data_info = data_loader.get_data_info()
        if "error" not in data_info:
            st.write(f"**Total Records:** {data_info['total_records']}")
            st.write(f"**Classes:** {', '.join(data_info['classes'])}")
            st.write(f"**Regions:** {', '.join(data_info['regions'])}")
            st.write(f"**Date Range:** {data_info['date_range']['earliest']} to {data_info['date_range']['latest']}")
        
        # AI Status
        st.markdown('<div class="sidebar-header">🤖 AI Status</div>', unsafe_allow_html=True)
        if query_parser.is_api_available():
            st.success("✅ OpenAI API Connected")
        else:
            st.warning("⚠️ Using Rule-based Parsing\n(Set OPENAI_API_KEY for AI features)")

    # Main content area
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown('<div class="query-box">', unsafe_allow_html=True)
        st.markdown("### 💬 Natural Language Query")
        
        # Query input
        user_query = st.text_input(
            "Ask about student data in plain English:",
            placeholder="e.g., Which students haven't submitted their homework yet?",
            key="user_query"
        )
        
        # Example queries
        with st.expander("💡 Example Queries"):
            suggestions = query_parser.get_query_suggestions()
            for suggestion in suggestions:
                if st.button(suggestion, key=f"suggest_{suggestions.index(suggestion)}"):
                    st.session_state.user_query = suggestion
                    st.rerun()
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown("### ⚡ Quick Actions")
        
        if st.button("🔄 Refresh Data"):
            st.cache_resource.clear()
            st.rerun()
        
        if st.button("👁️ Show All Records"):
            st.session_state.user_query = ""
            st.rerun()
        
        if st.button("🗑️ Clear Results"):
            if 'query_results' in st.session_state:
                del st.session_state.query_results
            st.rerun()
        
        if st.button("🧠 Clear AI Memory"):
            query_parser.clear_memory()
            st.success("AI conversation memory cleared!")

    # Process query and display results
    if st.session_state.user_query:
        st.markdown("### 📊 Query Results")
        
        # Check if admin role is set
        admin_info = role_filter.get_admin_info()
        if not admin_info['has_access']:
            st.error("⚠️ Please select your class and region in the sidebar to access data.")
            st.stop()
        
        # Get filtered data based on role
        filtered_data = role_filter.get_filtered_data()
        
        # Apply natural language query
        with st.spinner("Processing your query..."):
            try:
                query_results = query_parser.parse_query(st.session_state.user_query, filtered_data)
                st.session_state.query_results = query_results
            except Exception as e:
                st.error(f"Error processing query: {str(e)}")
                st.stop()
        
        # Display results
        if len(query_results) > 0:
            # Show metrics
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.metric("Results", len(query_results))
            with col2:
                avg_score = round(query_results['quiz_score'].mean(), 2) if len(query_results) > 0 else 0
                st.metric("Avg Score", avg_score)
            with col3:
                submitted_count = len(query_results[query_results['submission_status'] == 'Submitted'])
                st.metric("Submitted", submitted_count)
            with col4:
                not_submitted_count = len(query_results[query_results['submission_status'] == 'Not Submitted'])
                st.metric("Not Submitted", not_submitted_count)
            
            # Display table
            st.dataframe(
                query_results,
                use_container_width=True,
                hide_index=True
            )
            
            # Download button
            csv = query_results.to_csv(index=False)
            st.download_button(
                label="📥 Download Results as CSV",
                data=csv,
                file_name=f"query_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                mime="text/csv"
            )
        else:
            st.warning("No results found for your query.")
            st.info("Try modifying your query or check if the data exists for your selected class and region.")
    
    elif 'query_results' not in st.session_state:
        # Show current filtered data if no query
        admin_info = role_filter.get_admin_info()
        if admin_info['has_access']:
            st.markdown("### 📋 Current Data View")
            filtered_data = role_filter.get_filtered_data()
            
            if len(filtered_data) > 0:
                st.dataframe(
                    filtered_data,
                    use_container_width=True,
                    hide_index=True
                )
            else:
                st.info("No data available for the selected class and region.")
        else:
            st.info("👈 Please select your class and region in the sidebar to view data.")

    # Footer
    st.markdown("---")
    st.markdown(
        """
        <div style='text-align: center; color: #666; font-size: 0.8rem;'>
        🎓 School Admin Panel | AI-Powered Student Data Query System | Built with Streamlit & LangChain
        </div>
        """,
        unsafe_allow_html=True
    )

if __name__ == "__main__":
    main()
