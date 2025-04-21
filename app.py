"""
Cognitive Biases Interactive - Main Streamlit Application

gcloud builds submit --tag gcr.io/bionic-ventures/cognitive-biases-app

gcloud run deploy cognitive-biases-service \
  --image gcr.io/bionic-ventures/cognitive-biases-app \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated \
  --region=europe-west1 \
  --memory=1Gi \
  --cpu=1 \
  --min-instances=0 \
  --concurrency=10

"""
import streamlit as st
from utils.styles import load_css
from utils.intro import show_introduction
from experiments import get_experiment, EXPERIMENTS

# Configure the page
st.set_page_config(
    page_title="CBI - Cognitive Biases Explorer",
    page_icon="🧠",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# Load custom CSS styles
st.markdown(load_css(), unsafe_allow_html=True)

# App Header
col1, col2 = st.columns([1, 5])
with col1:
    st.markdown("# 🧠")
with col2:
    st.markdown("## CBI - Cognitive Biases Explorer")

st.markdown("---")

# Create tabs for different sections
tabs = [f"{name.replace('_', ' ').title()} Experiment" for name in EXPERIMENTS.keys()]
selected_tab = st.tabs(tabs)

# Introduction Tab
# with selected_tab[-1]:
    # show_introduction()

# Experiment Tabs
for i, (name, _) in enumerate(EXPERIMENTS.items(), 0):
    with selected_tab[i]:
        experiment = get_experiment(name)
        experiment.render()

# Footer
st.markdown('<footer>©CBI Research 2024</footer>', unsafe_allow_html=True)