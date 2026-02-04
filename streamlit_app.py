import streamlit as st
import requests
import time

# Page configuration
st.set_page_config(
    page_title="Agentic AI System",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        color: #1f77b4;
        margin-bottom: 1rem;
    }
    .sub-header {
        text-align: center;
        color: #666;
        margin-bottom: 2rem;
    }
    .step-box {
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
        border-left: 4px solid #1f77b4;
        background-color: #f0f2f6;
    }
    .success-box {
        padding: 1rem;
        border-radius: 0.5rem;
        background-color: #d4edda;
        border-left: 4px solid #28a745;
        margin: 1rem 0;
    }
    .error-box {
        padding: 1rem;
        border-radius: 0.5rem;
        background-color: #f8d7da;
        border-left: 4px solid #dc3545;
        margin: 1rem 0;
    }
    </style>
""", unsafe_allow_html=True)

# Header
st.markdown('<div class="main-header">🤖 Agentic AI System</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Multi-Agent AI Pipeline for Complex Tasks</div>', unsafe_allow_html=True)

# Sidebar with information
with st.sidebar:
    st.header("📋 About")
    st.info("""
    This system uses multiple specialized AI agents to handle complex tasks:
    
    **🔍 Retriever Agent**
    - Gathers relevant information
    
    **📊 Analyzer Agent**
    - Analyzes and summarizes data
    
    **✍️ Writer Agent**
    - Creates final content
    """)
    
    st.header("💡 Example Tasks")
    st.markdown("""
    - Find 3 recent AI research papers, summarize them, and write a LinkedIn post
    - Research the latest trends in quantum computing and create a blog outline
    - Analyze top 5 startups in fintech and write an investment brief
    - Summarize recent climate change news and draft a newsletter
    """)
    
    st.header("⚙️ Settings")
    api_url = st.text_input("API URL", value="http://localhost:8000")
    timeout = st.slider("Request Timeout (seconds)", 30, 300, 120)

# Main interface
st.markdown("---")

# Task input
col1, col2 = st.columns([4, 1])
with col1:
    task = st.text_area(
        "Enter your complex task:",
        placeholder="e.g., Find 3 recent AI research papers, summarize them, and write a LinkedIn post",
        height=100,
        help="Describe a multi-step task that requires research, analysis, and content creation"
    )

with col2:
    st.markdown("<br>", unsafe_allow_html=True)
    run_button = st.button("🚀 Run Task", type="primary", use_container_width=True)
    clear_button = st.button("🗑️ Clear", use_container_width=True)

if clear_button:
    st.rerun()

# Results section
if run_button:
    if not task.strip():
        st.error("⚠️ Please enter a task before running!")
    else:
        st.markdown("---")
        st.subheader("📡 Processing Pipeline")
        
        # Create placeholders for streaming output
        status_placeholder = st.empty()
        progress_bar = st.progress(0)
        output_container = st.container()
        
        try:
            # Show initial status
            with status_placeholder:
                st.info("🔄 Connecting to API and initiating task...")
            
            # Make streaming request
            response = requests.get(
                f"{api_url}/run",
                params={"task": task},
                stream=True,
                timeout=timeout
            )
            
            # Check if request was successful
            if response.status_code != 200:
                st.error(f"❌ API Error: {response.status_code} - {response.text}")
            else:
                # Process streaming response
                full_output = ""
                step_counter = 0
                current_display = st.empty()
                
                # Accumulate text to display
                for i, chunk in enumerate(response.iter_lines(decode_unicode=True)):
                    if chunk:
                        # Add chunk to full output
                        full_output += chunk + "\n"
                        
                        # Update progress (simulated based on chunks received)
                        progress = min((i + 1) * 3, 100)
                        progress_bar.progress(progress)
                        
                        # Display accumulated output in real-time
                        with current_display.container():
                            # Split output by lines and display with appropriate styling
                            lines = full_output.strip().split('\n')
                            for line in lines:
                                if line.strip():
                                    if "Step 1" in line or "Retrieving" in line:
                                        st.markdown(f'<div class="step-box">🔍 {line}</div>', unsafe_allow_html=True)
                                    elif "Step 2" in line or "Analyzing" in line:
                                        st.markdown(f'<div class="step-box">📊 {line}</div>', unsafe_allow_html=True)
                                    elif "Step 3" in line or "Writing" in line:
                                        st.markdown(f'<div class="step-box">✍️ {line}</div>', unsafe_allow_html=True)
                                    elif "Task Completed" in line or "completed successfully" in line:
                                        st.markdown(f'<div class="success-box">✅ {line}</div>', unsafe_allow_html=True)
                                    else:
                                        st.markdown(line)
                        
                        # Small delay for better visual effect
                        time.sleep(0.05)
                
                # Complete progress
                progress_bar.progress(100)
                
                # Show success message
                with status_placeholder:
                    st.markdown(
                        '<div class="success-box">✅ Task completed successfully!</div>',
                        unsafe_allow_html=True
                    )
                
                # Show full output in expandable section
                st.markdown("---")
                with st.expander("📄 View Full Output", expanded=False):
                    st.text_area(
                        "Complete Response:",
                        value=full_output,
                        height=300,
                        disabled=True
                    )
                
                # Download button
                st.download_button(
                    label="💾 Download Output",
                    data=full_output,
                    file_name=f"agentic_output_{int(time.time())}.txt",
                    mime="text/plain"
                )
                
        except requests.exceptions.Timeout:
            progress_bar.empty()
            with status_placeholder:
                st.markdown(
                    f'<div class="error-box">⏱️ Request timed out after {timeout} seconds. Please try again or increase the timeout in settings.</div>',
                    unsafe_allow_html=True
                )
        
        except requests.exceptions.ConnectionError:
            progress_bar.empty()
            with status_placeholder:
                st.markdown(
                    f'<div class="error-box">🔌 Could not connect to API at {api_url}. Please check if the FastAPI server is running.</div>',
                    unsafe_allow_html=True
                )
        
        except Exception as e:
            progress_bar.empty()
            with status_placeholder:
                st.markdown(
                    f'<div class="error-box">❌ An error occurred: {str(e)}</div>',
                    unsafe_allow_html=True
                )

# Footer
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: #666; padding: 1rem;'>
        <p>Built with ❤️ using FastAPI, Redis, and Groq LLM</p>
        <p>Multi-Agent AI System | Async Orchestration | Real-time Streaming</p>
    </div>
    """,
    unsafe_allow_html=True
)