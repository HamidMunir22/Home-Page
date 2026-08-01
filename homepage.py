import streamlit as st

# --- Page Configuration ---
st.set_page_config(page_title="Deep Learning Portfolio", layout="wide")

# --- Header Section ---
st.title("🚀 Deep Learning Project Dashboard")
st.subheader("Final Assignments Portfolio")
st.write("Welcome! This home page showcases the deep learning models developed for sentiment analysis and digit recognition.")

# --- Navigation Sidebar ---
st.sidebar.title("Navigation")
selection = st.sidebar.radio("Go to:", ["Home", "Sentiment Analysis", "Digit Recognition", "Diabetes Prediction"])

# --- Home Page Content ---
if selection == "Home":
    st.info("Select a project from the sidebar to view the model details and performance.")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 📝 Task 1: Sentiment Analysis")
        st.write("A BiLSTM model to classify tweets into Positive, Negative, or Neutral categories.")
        st.button("View Sentiment Project")

    with col2:
        st.markdown("### 🔢 Task 2: Digit Recognition")
        st.write("A CNN model trained on the MNIST dataset to identify handwritten digits (0-9).")
        st.button("View CNN Project")

# --- Project Details (Placeholders) ---
elif selection == "Sentiment Analysis":
    st.header("Tweet Sentiment Analysis")
    st.write("**Model:** Bidirectional LSTM")
    st.write("**Status:** Completed & Evaluated")
    st.image("https://miro.medium.com/max/1400/1*9N_3D90-m9f7p9a9a9a9a9.png", caption="BiLSTM Architecture", width=400)

elif selection == "Digit Recognition":
    st.header("Handwritten Digit Recognition")
    st.write("**Model:** Convolutional Neural Network (CNN)")
    st.write("**Dataset:** MNIST")
    st.image("https://upload.wikimedia.org/wikipedia/commons/2/27/MnistExamples.png", caption="MNIST Samples", width=400)

elif selection == "Diabetes Prediction":
    st.header("Diabetes Prediction")
    st.write("**Model:** Artificial Neural Network (ANN)")
    st.write("**Task:** Binary Classification")

# --- Footer ---
st.sidebar.markdown("---")
st.sidebar.write("Developed by: [Your Name]")