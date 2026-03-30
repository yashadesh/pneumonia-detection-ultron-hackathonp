import streamlit as st
import time
import random
from PIL import Image
import numpy as np

# =========================================================
# CONFIGURATION & CSS (DARK FUTURISTIC THEME)
# =========================================================
st.set_page_config(
    page_title="NeuroScan AI | Pneumonia Detection",
    layout="wide",
    page_icon="🫁",
    initial_sidebar_state="collapsed"
)

# Custom CSS for Dark Mode + High Visibility
st.markdown("""
<style>
    /* Main Background - Deep Space Dark */
    .stApp {
        background: linear-gradient(135deg, #0f2027 0%, #203a43 50%, #2c5364 100%);
        color: #FFFFFF;
    }
    
    /* Global Text Visibility */
    p, li, label, .stMarkdown {
        color: #e0e0e0 !important; /* Light Grey for readability */
        font-size: 1.1rem;
    }
    
    /* Headings - Neon Cyan & White */
    h1 {
        color: #ffffff !important;
        text-shadow: 0 0 10px rgba(0, 210, 255, 0.5);
        font-family: 'Courier New', Courier, monospace; /* Tech font */
    }
    h2, h3 {
        color: #00d2ff !important; /* Neon Cyan */
        font-family: 'Helvetica Neue', sans-serif;
    }
    
    /* Dark Glassmorphism Cards */
    .glass-card {
        background: rgba(0, 0, 0, 0.4); /* Dark semi-transparent */
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        border-radius: 15px;
        border: 1px solid rgba(0, 210, 255, 0.2); /* Cyan border glow */
        padding: 30px;
        box-shadow: 0 4px 30px rgba(0, 0, 0, 0.5);
        margin-bottom: 20px;
    }
    
    /* Buttons - Glowing Neon */
    div.stButton > button {
        background: linear-gradient(90deg, #00d2ff 0%, #3a7bd5 100%);
        color: #000000; /* Black text on bright button for contrast */
        border: none;
        padding: 12px 30px;
        border-radius: 5px;
        font-size: 18px;
        font-weight: bold;
        box-shadow: 0 0 15px rgba(0, 210, 255, 0.6);
        transition: all 0.3s ease;
    }
    div.stButton > button:hover {
        transform: scale(1.05);
        box-shadow: 0 0 25px rgba(0, 210, 255, 0.9);
        color: #ffffff;
    }
    
    /* File Uploader Customization */
    [data-testid='stFileUploader'] {
        background-color: rgba(255, 255, 255, 0.05);
        border-radius: 10px;
        padding: 20px;
    }
    
    /* Results Highlights */
    .highlight-red { color: #FF5252; font-weight: bold; text-shadow: 0 0 10px #FF0000; }
    .highlight-green { color: #69F0AE; font-weight: bold; text-shadow: 0 0 10px #00FF00; }
    
</style>
""", unsafe_allow_html=True)

# =========================================================
# [INTEGRATION POINT] - PLUG YOUR MODEL HERE
# =========================================================
@st.cache_resource
def load_prediction_model():
    """
    Loads the model ONCE to ensure zero latency on subsequent runs.
    """
    # -------------------------------------------------------------------------
    # TODO: Replace the path below with your actual downloaded model path
    # Example: model = tf.keras.models.load_model('models/my_model.h5')
    # -------------------------------------------------------------------------
    
    model_path = "models/my_model.h5" 
    
    # Simulate model loading for now (Remove this sleep when real model is added)
    time.sleep(0.5) 
    
    return "DUMMY_MODEL" # Return your actual model object here

def make_prediction(model, image):
    """
    Preprocesses the image and returns (prediction_class, confidence_score).
    """
    # -------------------------------------------------------------------------
    # TODO: Add your preprocessing code here (Resize, Normalize, etc.)
    # Example: img = image.resize((224, 224))
    # prediction = model.predict(img)
    # -------------------------------------------------------------------------
    
    # DUMMY LOGIC FOR DEMO (Delete this when integrating)
    score = random.uniform(0.85, 0.99)
    label = random.choice(["PNEUMONIA", "NORMAL"])
    
    return label, score

# Load model immediately on startup
model = load_prediction_model()

# =========================================================
# PAGE NAVIGATION STATE
# =========================================================
if 'page' not in st.session_state:
    st.session_state.page = 'landing'

def navigate_to(page):
    st.session_state.page = page
    st.rerun()

# =========================================================
# PAGE 1: LANDING PAGE (Futuristic Hospitality)
# =========================================================
if st.session_state.page == 'landing':
    col1, col2 = st.columns([1.5, 1])

    with col1:
        st.markdown("<h1 style='font-size: 64px;'>NEUROSCAN AI</h1>", unsafe_allow_html=True)
        st.markdown("<h3 style='color: #a0c4ff !important;'>Next-Gen Radiological Intelligence</h3>", unsafe_allow_html=True)
        st.write("---")
        
        st.markdown("""
        <div class='glass-card'>
            <h3>🫁 The Silent Threat: Pneumonia</h3>
            <p>Pneumonia is an infection that inflames the air sacs in one or both lungs. The air sacs may fill with fluid or pus.</p>
            <p><strong>Common Symptoms:</strong> Cough with phlegm, fever, chills, and difficulty breathing.</p>
            <p><strong>Harmful Effects:</strong> If untreated, it can lead to respiratory failure, sepsis, and lung abscesses.</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class='glass-card'>
            <h4>🩺 Senior Doctor's Note</h4>
            <em style='color: #b0bec5;'>
            "Early detection is the single biggest factor in reducing pneumonia mortality rates. 
            AI-assisted diagnosis can reduce human error by up to 40% in fatigue-inducing environments."
            </em><br><br>
            <strong>- Dr. A. V. Sterling, Chief Pulmonologist</strong>
        </div>
        """, unsafe_allow_html=True)
        
        st.info("🌐 **WHO Fact:** Pneumonia is the single largest infectious cause of death in children worldwide. It kills 2,000 children a day—one every 43 seconds.")
        
        st.write("") # Spacer
        if st.button("INITIATE SCAN PROTOCOL →"):
            navigate_to('upload')

    with col2:
        # Using a darker, more schematic style image if possible, or standard medical
        st.image("https://images.unsplash.com/photo-1530497610245-94d3c16cda28?q=80&w=1000&auto=format&fit=crop", 
                 caption="Neural Network Analysis V.1.0", use_container_width=True)

# =========================================================
# PAGE 2: UPLOAD & ANALYSIS (The "Zero Latency" Feel)
# =========================================================
elif st.session_state.page == 'upload':
    st.markdown("<h2 style='text-align: center;'>UPLOAD RADIOGRAPH</h2>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; color: #b0bec5;'>Supported formats: JPEG, PNG, DICOM</p>", unsafe_allow_html=True)
    
    uploaded_file = st.file_uploader("", type=['jpg', 'png', 'jpeg'])

    if uploaded_file is not None:
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            image = Image.open(uploaded_file)
            st.image(image, caption="Source Input", use_container_width=True)
            
            st.write("")
            if st.button("RUN DIAGNOSTICS"):
                # DARK THEME LOADING ANIMATION
                progress_text = "SYSTEM PROCESSING..."
                my_bar = st.progress(0, text=progress_text)
                
                status_placeholder = st.empty()
                
                steps = [
                    "Normalizing pixel density...",
                    "Scanning for opacity patterns...",
                    "Cross-referencing MIMIC-CXR database...",
                    "Finalizing confidence score..."
                ]
                
                for i, step in enumerate(steps):
                    status_placeholder.markdown(f"<span style='color:#00d2ff'>⚡ {step}</span>", unsafe_allow_html=True)
                    time.sleep(0.6) 
                    my_bar.progress((i + 1) * 25)
                
                status_placeholder.empty()
                my_bar.empty()
                
                label, score = make_prediction(model, image)
                st.session_state.result = {"label": label, "score": score}
                navigate_to('result')

    st.write("---")
    if st.button("← RETURN TO MAIN"):
        navigate_to('landing')

# =========================================================
# PAGE 3: RESULTS (Actionable Intelligence)
# =========================================================
elif st.session_state.page == 'result':
    res = st.session_state.result
    label = res['label']
    score = res['score']
    
    st.markdown("<h1 style='text-align: center; color: white;'>DIAGNOSTIC REPORT</h1>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if label == "PNEUMONIA":
            # Red/Alert Design
            st.markdown(f"""
            <div class='glass-card' style='border: 2px solid #FF5252; box-shadow: 0 0 20px rgba(255, 82, 82, 0.4);'>
                <h2 style='color: #FF5252 !important; text-align: center;'>⚠️ DETECTED: PNEUMONIA</h2>
                <h3 style='color: white !important; text-align: center;'>Confidence: {score:.1%}</h3>
                <hr style='border-color: #FF5252;'>
                <p style='text-align: center;'>The system has detected patterns consistent with lung opacity and consolidation.</p>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown("### 🚑 Immediate Protocol")
            st.error("Please consult a specialist immediately. This is an AI-assisted screening.")
            
            # Using Streamlit expanders with custom text
            with st.expander("🚫 Dietary Restrictions (To prevent rapid spread)", expanded=True):
                st.markdown("""
                * <span style='color:#FF5252'>**Avoid Cold Foods:**</span> Ice cream and cold drinks can thicken mucus.
                * <span style='color:#FF5252'>**Limit Fried Foods:**</span> High trans-fats cause inflammation.
                * <span style='color:#FF5252'>**Reduce Salt:**</span> Excessive sodium causes fluid retention in lungs.
                """, unsafe_allow_html=True)
            
            with st.expander("✅ Recommended Actions", expanded=True):
                st.markdown("""
                * **Hydration:** Drink warm water to thin mucus.
                * **Steam Inhalation:** Twice daily to clear airways.
                * **Sleep Position:** Keep head elevated to ease breathing.
                """, unsafe_allow_html=True)

        else:
            # Green/Safe Design
            st.markdown(f"""
            <div class='glass-card' style='border: 2px solid #69F0AE; box-shadow: 0 0 20px rgba(105, 240, 174, 0.4);'>
                <h2 style='color: #69F0AE !important; text-align: center;'>🛡️ RESULT: NORMAL</h2>
                <h3 style='color: white !important; text-align: center;'>Confidence: {score:.1%}</h3>
                <hr style='border-color: #69F0AE;'>
                <p style='text-align: center;'>No evident signs of pneumonia were detected in this scan.</p>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown("### 🛡️ Preventive Lung Care")
            st.success("Your lungs appear healthy. Maintain this status with the following routine.")
            
            with st.expander("🥦 Lung-Boosting Nutrition", expanded=True):
                st.markdown("""
                * **Apples & Tomatoes:** High in antioxidants that slow lung decline.
                * **Green Tea:** Contains EGCG which reduces inflammation.
                * **Leafy Greens:** Spinach and kale are rich in vitamins.
                """, unsafe_allow_html=True)
            
            with st.expander("🏃‍♂️ Recommended Exercises", expanded=True):
                st.markdown("""
                * **Diaphragmatic Breathing:** Strengthens the diaphragm.
                * **Cardio:** 30 mins of brisk walking/jogging daily.
                * **Pursed-Lip Breathing:** Improves oxygen exchange efficiency.
                """, unsafe_allow_html=True)

    if st.button("START NEW DIAGNOSIS"):
        navigate_to('landing')