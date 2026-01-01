import streamlit as st
import random

st.set_page_config(page_title="AI Emotion Detector", page_icon="😊", layout="centered")

# --- Title ---
st.markdown(
    """
    <h1 style='text-align: center; color: #FF4B4B;'>😊 AI Emotion Detector</h1>
    <p style='text-align: center;'>Type anything and the AI will guess your emotion!</p>
    """,
    unsafe_allow_html=True
)

# --- Input Box ---
user_text = st.text_area("✨ Write something here...", height=150)

# Fake emotion predictions (beginner-friendly)
emotion_map = {
    "happy": "😄",
    "sad": "😢",
    "angry": "😡",
    "surprised": "😲",
    "love": "❤️",
    "fear": "😨",
    "neutral": "😐"
}

def simple_emotion_detector(text):
    text = text.lower()
    if any(word in text for word in ["happy", "great", "good", "awesome", "fun"]):
        return "happy"
    elif any(word in text for word in ["sad", "down", "cry", "upset"]):
        return "sad"
    elif any(word in text for word in ["angry", "mad", "rage"]):
        return "angry"
    elif any(word in text for word in ["love", "like", "beautiful"]):
        return "love"
    elif any(word in text for word in ["scared", "fear", "nervous"]):
        return "fear"
    else:
        return random.choice(list(emotion_map.keys()))

if st.button("🔍 Detect Emotion"):
    if user_text.strip() == "":
        st.warning("Please type something first!")
    else:
        emotion = simple_emotion_detector(user_text)
        st.success(f"Detected Emotion: {emotion_map[emotion]}  **{emotion.upper()}**")

