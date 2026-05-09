import streamlit as st
from analyst import load_data, suggest_prompts, prompt_to_code, run_code, ask_llm
import pandas as pd

st.set_page_config(page_title="AI Data Analyst Pro", page_icon="✨", layout="wide", initial_sidebar_state="expanded")

# Ultra-Premium Modern BI Dashboard CSS
st.markdown("""
    <style>
    /* Hide Streamlit Default Elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    /* Global Dark Mode & Typography */
    .stApp {
        background-color: #0A0A0B;
        color: #EDEDED;
        font-family: 'Inter', sans-serif;
    }

    /* Glassmorphism Sidebar */
    [data-testid="stSidebar"] {
        background: rgba(15, 15, 17, 0.8) !important;
        backdrop-filter: blur(20px) !important;
        border-right: 1px solid rgba(255, 255, 255, 0.05);
    }

    /* BI Dashboard Metric Cards */
    div[data-testid="stMetric"] {
        background: linear-gradient(145deg, #151619, #0B0C0E);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 16px;
        padding: 20px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.4);
        transition: transform 0.3s ease;
    }
    div[data-testid="stMetric"]:hover {
        transform: translateY(-3px);
        border-color: rgba(0, 242, 254, 0.3);
    }
    div[data-testid="stMetricValue"] {
        font-size: 2.5rem;
        font-weight: 800;
        background: linear-gradient(90deg, #4facfe 0%, #00f2fe 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    div[data-testid="stMetricLabel"] {
        color: #A0A0A0 !important;
        font-size: 1rem !important;
        text-transform: uppercase;
        letter-spacing: 1px;
    }

    /* Premium Centered Title */
    .premium-title {
        background: linear-gradient(90deg, #4facfe 0%, #00f2fe 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 4rem !important;
        font-weight: 900;
        letter-spacing: -1.5px;
        margin-bottom: 0.5rem;
        text-align: center;
    }
    .subtitle {
        text-align: center;
        font-size: 1.2rem;
        color: #8b949e;
        margin-bottom: 3rem;
        font-weight: 400;
    }

    /* Glowing Primary Button */
    .stButton>button {
        background: linear-gradient(90deg, #4facfe 0%, #00f2fe 100%);
        color: #000;
        border: none;
        border-radius: 10px;
        font-weight: 700;
        font-size: 1.1rem;
        padding: 0.6rem 2rem;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(0, 242, 254, 0.2);
    }
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(0, 242, 254, 0.4);
        color: #000;
    }

    /* Input Fields Modernization */
    .stTextInput>div>div>input, .stTextArea>div>div>textarea, .stSelectbox>div>div>div {
        background-color: #121315 !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        color: white !important;
        border-radius: 10px !important;
    }
    .stTextInput>div>div>input:focus, .stTextArea>div>div>textarea:focus {
        border-color: #00f2fe !important;
        box-shadow: 0 0 0 1px #00f2fe !important;
    }

    /* Expander Styling */
    .streamlit-expanderHeader {
        background-color: #121315 !important;
        border-radius: 10px !important;
        border: 1px solid rgba(255,255,255,0.05) !important;
    }
    
    /* File Uploader styling */
    [data-testid="stFileUploadDropzone"] {
        border: 2px dashed rgba(0, 242, 254, 0.4);
        background-color: rgba(0, 242, 254, 0.02);
        border-radius: 16px;
    }
    
    /* Animated Hero Section */
    .hero-container {
        padding: 4rem 2rem;
        border-radius: 24px;
        background: linear-gradient(-45deg, #0A0A0B, #1A1A24, #001A2C, #0B1120);
        background-size: 400% 400%;
        animation: gradientBG 12s ease infinite;
        text-align: center;
        margin-bottom: 3rem;
        box-shadow: 0 10px 40px rgba(0,0,0,0.6);
        border: 1px solid rgba(0, 242, 254, 0.1);
        position: relative;
        overflow: hidden;
    }
    .hero-container::before {
        content: "";
        position: absolute;
        top: -50%; left: -50%; width: 200%; height: 200%;
        background: radial-gradient(circle, rgba(0,242,254,0.05) 0%, transparent 60%);
        animation: rotateGlow 20s linear infinite;
    }
    @keyframes gradientBG {
        0% {background-position: 0% 50%;}
        50% {background-position: 100% 50%;}
        100% {background-position: 0% 50%;}
    }
    @keyframes rotateGlow {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }
    
    /* Floating Animation for Cards */
    @keyframes float {
        0% { transform: translateY(0px); }
        50% { transform: translateY(-8px); }
        100% { transform: translateY(0px); }
    }
    div[data-testid="stMetric"] {
        animation: float 6s ease-in-out infinite;
    }
    
    /* Icon Styling */
    .hero-icon {
        font-size: 4rem;
        background: linear-gradient(90deg, #4facfe 0%, #00f2fe 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 1rem;
    }
    </style>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
""", unsafe_allow_html=True)

st.markdown('''
<div class="hero-container">
    <i class="fa-solid fa-chart-pie hero-icon"></i>
    <i class="fa-solid fa-wand-magic-sparkles hero-icon" style="margin-left: -15px; font-size: 2.5rem; position: absolute; transform: translateY(-10px);"></i>
    <h1 class="premium-title">AI Data Analyst Pro</h1>
    <p class='subtitle'>Upload your datasets and let our intelligent engine uncover hidden insights instantly.</p>
</div>
''', unsafe_allow_html=True)

st.sidebar.markdown("## ⚙️ Engine Settings")
use_llm = st.sidebar.toggle("🧠 Enable Local AI Engine", value=False)

if use_llm:
    llm_model = st.sidebar.text_input("Local Model Name (Ollama)", value="llama3.1")
    st.sidebar.caption("The app will automatically connect to your local Ollama instance on port 11434.")
else:
    llm_model = "llama3.1"
    st.sidebar.caption("Enable this to unlock custom prompts. Requires Ollama installed locally.")

st.sidebar.markdown("---")
st.sidebar.info("💡 **Tip:** To get the best charts, keep your prompts specific and mention exactly what you want on the X and Y axes!")

st.markdown("### 📁 1. Upload Dataset")
uploaded = st.file_uploader("Upload CSV, Excel, or JSON format", type=["csv","xls","xlsx","json"])

if uploaded is None:
    st.info("Upload a dataset to get started. Suggestions will appear automatically.")
    st.stop()

# Load data
try:
    df = load_data(uploaded)
except Exception as e:
    st.error(f"Failed to load file: {e}")
    st.stop()

st.success("✅ File successfully loaded!")

# Show dataset metrics in a beautiful dashboard row
st.markdown("### 📊 Dataset Overview")
m1, m2, m3 = st.columns(3)
m1.metric("Total Rows", f"{len(df):,}")
m2.metric("Total Columns", f"{len(df.columns):,}")
memory_mb = df.memory_usage(deep=True).sum() / (1024 * 1024)
m3.metric("Memory Size", f"{memory_mb:.2f} MB")

with st.expander("🔍 Preview data (first 100 rows)"):
    st.dataframe(df.head(100), use_container_width=True)

# Generate suggestions
suggestions = suggest_prompts(df)

st.markdown("---")
st.markdown("### 🤖 2. Ask the AI Analyst")
col1, col2 = st.columns([3,1])
with col1:
    selected = st.selectbox("Choose a suggested prompt", options=suggestions)
    custom = st.text_area("Or write a custom prompt (leave blank to use the selected suggestion)", height=80)
with col2:
    st.markdown("**Quick actions**")
    if st.button("Show suggestions again"):
        st.write(suggestions)

# Determine final prompt
final_prompt = custom.strip() if custom and custom.strip() else selected

st.markdown("#### ✨ Final prompt")
st.info(final_prompt)

# Run button
if st.button("Run analysis"):
    with st.spinner("Running..."):
        # First try deterministic conversion
        code = prompt_to_code(final_prompt, df)
        if code:
            res = run_code(df, code)
        else:
            # No deterministic code found. If user requested LLM, send the prompt.
            if use_llm:
                # craft a system instruction that asks for python in a ```python``` block that uses df, pd, plt
                system = (
                    "You are a helpful data analyst and will respond with Python code only.\n"
                    "You must return code inside a ```python ... ``` block. The DataFrame is named `df`.\n"
                    "Use pandas for data manipulation and matplotlib for charts. Do not import heavy libs.\n"
                    "If returning a chart, produce matplotlib code that draws the figure (no show()) and nothing else.\n"
                    "IMPORTANT: For charts (especially pie charts), always limit to the top 10 categories or group small values to prevent messy, overcrowded plots.\n"
                    "IMPORTANT: To return data (like a filtered DataFrame or calculation), you MUST assign it to a variable named `result`. For example: `result = df[df['col'] > 5]`\n"
                )
                
                # Provide schema context so the LLM doesn't guess column names
                schema_context = f"The dataset has {len(df)} rows. Here are the columns and their types:\n"
                for col, dtype in df.dtypes.items():
                    schema_context += f"- '{col}': {dtype}\n"
                    
                raw = system + "\n" + schema_context + "\n# User prompt: " + final_prompt
                llm_out = ask_llm(raw, model=llm_model)
                
                if llm_out.startswith("[LLM-missing]") or llm_out.startswith("[LLM-"):
                    st.warning("LLM unavailable or returned an error. Falling back to built-in behavior is not possible for this custom prompt.")
                    st.write(llm_out)
                    st.stop()
                    
                # attempt to extract python block
                if "```python" in llm_out:
                    try:
                        code = llm_out.split("```python")[1].split("```")[0]
                        with st.expander("View Generated Code"):
                            st.code(code, language="python")
                        res = run_code(df, code)
                    except Exception as e:
                        st.error(f"Failed to execute code from LLM: {e}")
                        st.write(llm_out)
                        st.stop()
                else:
                    st.error("LLM did not return a python code block. Showing raw LLM output:")
                    st.write(llm_out)
                    st.stop()
            else:
                st.error("This is a custom prompt that the app cannot deterministically convert to code. Enable 'Use local LLM' in the sidebar to let a local model generate Python, or edit your prompt to match one of the suggested patterns.")
                st.stop()
                
    # Display result
    if res["type"] == "text":
        st.markdown("#### Output (text)")
        st.text(res["output"])
    elif res["type"] == "dataframe":
        st.markdown("#### Output (table)")
        st.dataframe(res["df"])
        # Provide CSV download
        csv = res["df"].to_csv(index=False).encode("utf-8")
        st.download_button("Download result as CSV", data=csv, file_name="result.csv", mime="text/csv")
    elif res["type"] == "image":
        st.markdown("#### Output (chart)")
        st.image(res["path"], use_column_width=True)
    else:
        st.write("Unknown result type", res)
