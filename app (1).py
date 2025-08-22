import streamlit as st
import os
import io
from datetime import datetime
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from document_processor import DocumentProcessor
from ai_analyst import AIAnalyst
from utils import format_briefing_for_download, create_risk_chart, create_opportunity_chart

# Configure page
st.set_page_config(
    page_title="GenAI Boardroom Analyst",
    page_icon="📊",
    layout="wide"
)

# Initialize session state
if "documents" not in st.session_state:
    st.session_state.documents = []
if "analysis_results" not in st.session_state:
    st.session_state.analysis_results = None
if "processing_complete" not in st.session_state:
    st.session_state.processing_complete = False

# Initialize processors
@st.cache_resource
def get_processors():
    doc_processor = DocumentProcessor()
    ai_analyst = AIAnalyst()
    return doc_processor, ai_analyst

doc_processor, ai_analyst = get_processors()

# Main header
st.title("🏢 GenAI Boardroom Analyst")
st.markdown("### AI-powered financial document analysis for executive decision making")

# Sidebar for document management
with st.sidebar:
    st.header("📁 Document Management")
    
    # File uploader
    uploaded_files = st.file_uploader(
        "Upload Financial Documents",
        type=['pdf', 'txt'],
        accept_multiple_files=True,
        help="Upload earnings call transcripts, analyst reports, and financial documents"
    )
    
    if uploaded_files:
        for uploaded_file in uploaded_files:
            # Check if file is already processed
            file_exists = any(doc['name'] == uploaded_file.name for doc in st.session_state.documents)
            
            if not file_exists:
                with st.spinner(f"Processing {uploaded_file.name}..."):
                    try:
                        # Process document
                        content = doc_processor.extract_text(uploaded_file)
                        
                        # Store document info
                        doc_info = {
                            'name': uploaded_file.name,
                            'type': uploaded_file.type,
                            'size': uploaded_file.size,
                            'content': content,
                            'upload_time': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                        }
                        
                        st.session_state.documents.append(doc_info)
                        st.success(f"✅ {uploaded_file.name} processed successfully")
                        
                    except Exception as e:
                        st.error(f"❌ Failed to process {uploaded_file.name}: {str(e)}")
    
    # Display uploaded documents
    if st.session_state.documents:
        st.subheader("📋 Uploaded Documents")
        for i, doc in enumerate(st.session_state.documents):
            with st.expander(f"{doc['name']} ({doc['size']} bytes)"):
                st.text(f"Type: {doc['type']}")
                st.text(f"Uploaded: {doc['upload_time']}")
                st.text(f"Content preview: {doc['content'][:200]}...")
                
                if st.button(f"Remove", key=f"remove_{i}"):
                    st.session_state.documents.pop(i)
                    st.rerun()
    
    # Clear all documents
    if st.session_state.documents:
        if st.button("🗑️ Clear All Documents", type="secondary"):
            st.session_state.documents = []
            st.session_state.analysis_results = None
            st.session_state.processing_complete = False
            st.rerun()

# Main content area
if not st.session_state.documents:
    st.info("👆 Upload financial documents to begin analysis")
    
    # Show example of what the system can analyze
    with st.expander("📖 What can this system analyze?"):
        st.markdown("""
        **Document Types Supported:**
        - 📞 Quarterly earnings call transcripts
        - 📊 Analyst reports and research notes  
        - 📈 Financial statements and SEC filings
        - 📋 Corporate presentations and investor materials
        
        **Analysis Capabilities:**
        - 🎯 Risk identification and assessment
        - 🔍 Competitor analysis and positioning
        - 💡 Strategic recommendations
        - 📈 Market opportunity identification
        - 🚨 Early warning signals
        """)

else:
    # Analysis section
    col1, col2 = st.columns([2, 1])
    
    with col2:
        if st.button("🔍 Generate Executive Briefing", type="primary", use_container_width=True):
            st.session_state.processing_complete = False
            st.session_state.analysis_results = None
            
            # Combine all document content
            combined_content = "\n\n".join([doc['content'] for doc in st.session_state.documents])
            document_names = [doc['name'] for doc in st.session_state.documents]
            
            with st.spinner("🤖 AI is analyzing your documents... This may take a few minutes."):
                try:
                    # Generate analysis using AI
                    analysis = ai_analyst.generate_executive_briefing(combined_content, document_names)
                    st.session_state.analysis_results = analysis
                    st.session_state.processing_complete = True
                    st.success("✅ Analysis complete!")
                    
                except Exception as e:
                    st.error(f"❌ Analysis failed: {str(e)}")
                    st.error("Please check your OpenAI API key and try again.")
    
    with col1:
        st.subheader(f"📊 Analysis Status: {len(st.session_state.documents)} documents uploaded")
    
    # Display analysis results
    if st.session_state.processing_complete and st.session_state.analysis_results:
        analysis = st.session_state.analysis_results
        
        # Executive Summary
        st.header("📋 Executive Summary")
        st.markdown(analysis.get('executive_summary', 'No summary available'))
        
        # Key metrics in columns
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            risk_count = len(analysis.get('risks', []))
            st.metric("🚨 Risk Flags", risk_count)
        
        with col2:
            opp_count = len(analysis.get('opportunities', []))
            st.metric("💡 Opportunities", opp_count)
        
        with col3:
            rec_count = len(analysis.get('recommendations', []))
            st.metric("📈 Recommendations", rec_count)
        
        with col4:
            comp_count = len(analysis.get('competitors', []))
            st.metric("🏆 Competitors", comp_count)
        
        # Risk Analysis
        if analysis.get('risks'):
            st.header("🚨 Risk Analysis")
            
            # Risk visualization
            risk_chart = create_risk_chart(analysis['risks'])
            if risk_chart:
                st.plotly_chart(risk_chart, use_container_width=True)
            
            # Risk details
            for i, risk in enumerate(analysis['risks']):
                with st.expander(f"Risk {i+1}: {risk.get('title', 'Unnamed Risk')}"):
                    st.markdown(f"**Severity:** {risk.get('severity', 'Unknown')}")
                    st.markdown(f"**Impact:** {risk.get('impact', 'Not specified')}")
                    st.markdown(f"**Description:** {risk.get('description', 'No description available')}")
                    if risk.get('mitigation'):
                        st.markdown(f"**Mitigation:** {risk['mitigation']}")
        
        # Opportunities
        if analysis.get('opportunities'):
            st.header("💡 Strategic Opportunities")
            
            # Opportunity visualization
            opp_chart = create_opportunity_chart(analysis['opportunities'])
            if opp_chart:
                st.plotly_chart(opp_chart, use_container_width=True)
            
            # Opportunity details
            for i, opp in enumerate(analysis['opportunities']):
                with st.expander(f"Opportunity {i+1}: {opp.get('title', 'Unnamed Opportunity')}"):
                    st.markdown(f"**Potential Impact:** {opp.get('impact', 'Unknown')}")
                    st.markdown(f"**Priority:** {opp.get('priority', 'Not specified')}")
                    st.markdown(f"**Description:** {opp.get('description', 'No description available')}")
                    if opp.get('action_items'):
                        st.markdown(f"**Action Items:** {opp['action_items']}")
        
        # Competitor Analysis
        if analysis.get('competitors'):
            st.header("🏆 Competitor Analysis")
            
            # Create competitor comparison table
            if analysis['competitors']:
                comp_df = pd.DataFrame(analysis['competitors'])
                st.dataframe(comp_df, use_container_width=True)
        
        # Strategic Recommendations
        if analysis.get('recommendations'):
            st.header("📈 Strategic Recommendations")
            
            for i, rec in enumerate(analysis['recommendations']):
                st.subheader(f"Recommendation {i+1}: {rec.get('title', 'Unnamed Recommendation')}")
                st.markdown(f"**Priority:** {rec.get('priority', 'Not specified')}")
                st.markdown(f"**Timeframe:** {rec.get('timeframe', 'Not specified')}")
                st.markdown(rec.get('description', 'No description available'))
                
                if rec.get('expected_outcome'):
                    st.info(f"**Expected Outcome:** {rec['expected_outcome']}")
                
                st.markdown("---")
        
        # Market Positioning
        if analysis.get('market_positioning'):
            st.header("🎯 Market Positioning Insights")
            st.markdown(analysis['market_positioning'])
        
        # Download section
        st.header("📥 Download Report")
        
        # Generate downloadable report
        report_content = format_briefing_for_download(analysis, st.session_state.documents)
        
        col1, col2 = st.columns(2)
        with col1:
            st.download_button(
                label="📄 Download Executive Briefing (Text)",
                data=report_content,
                file_name=f"executive_briefing_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                mime="text/plain"
            )
        
        with col2:
            # Create CSV export for structured data
            if analysis.get('risks') or analysis.get('opportunities'):
                csv_data = []
                
                # Add risks
                for risk in analysis.get('risks', []):
                    csv_data.append({
                        'Type': 'Risk',
                        'Title': risk.get('title', 'Unnamed'),
                        'Severity/Priority': risk.get('severity', 'Unknown'),
                        'Description': risk.get('description', ''),
                        'Impact': risk.get('impact', ''),
                        'Action': risk.get('mitigation', '')
                    })
                
                # Add opportunities
                for opp in analysis.get('opportunities', []):
                    csv_data.append({
                        'Type': 'Opportunity',
                        'Title': opp.get('title', 'Unnamed'),
                        'Severity/Priority': opp.get('priority', 'Unknown'),
                        'Description': opp.get('description', ''),
                        'Impact': opp.get('impact', ''),
                        'Action': opp.get('action_items', '')
                    })
                
                if csv_data:
                    df = pd.DataFrame(csv_data)
                    csv_buffer = io.StringIO()
                    df.to_csv(csv_buffer, index=False)
                    
                    st.download_button(
                        label="📊 Download Data (CSV)",
                        data=csv_buffer.getvalue(),
                        file_name=f"analysis_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                        mime="text/csv"
                    )

# Footer
st.markdown("---")
st.markdown("*GenAI Boardroom Analyst - Powered by OpenAI GPT-4o*")
