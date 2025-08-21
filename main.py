import streamlit as st
import pandas as pd
from gtts import gTTS
import base64
from datetime import datetime
import pytz

# Title
st.title("Dream11 Auto Team Predictor 🏏")

# Match date & time
match_date = datetime(2025, 8, 25, 19, 30, tzinfo=pytz.timezone("Asia/Kolkata"))
st.subheader("📅 Match Date & Time:")
st.write(match_date.strftime("%d %B %Y, %I:%M %p (%Z)"))

# Example players (images can be replaced with real ones)
players = [
    {"name": "Player 1", "photo": "https://upload.wikimedia.org/wikipedia/commons/a/a3/June_odd-eyed-cat.jpg"},
    {"name": "Player 2", "photo": "https://upload.wikimedia.org/wikipedia/commons/3/3a/Cat03.jpg"},
    {"name": "Player 3", "photo": "https://upload.wikimedia.org/wikipedia/commons/0/0b/Cat_poster_1.jpg"},
]

# Auto team selection (demo picks first 2 players)
auto_team = players[:2]

st.subheader("📸 Selected Players with Photos:")
for p in auto_team:
    st.image(p["photo"], caption=p["name"], width=150)

# Convert team names to speech
team_text = "Selected Team: " + ", ".join([p["name"] for p in auto_team])
tts = gTTS(team_text)
tts.save("team.mp3")

# Play audio
with open("team.mp3", "rb") as f:
    audio_bytes = f.read()
st.audio(audio_bytes, format="audio/mp3")
