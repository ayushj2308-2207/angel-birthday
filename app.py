import streamlit as st
from PIL import Image
import time
import random

# Page config
st.set_page_config(
    page_title="Happy Birthday Angel 💖",
    layout="centered"
)

# Background + animation CSS
st.markdown("""
<style>
body {
    background: linear-gradient(135deg, #141e30, #243b55);
    overflow-x: hidden;
}
.heart {
    position: fixed;
    color: pink;
    animation: float 6s infinite;
}
@keyframes float {
    0% {transform: translateY(100vh); opacity: 0;}
    50% {opacity: 1;}
    100% {transform: translateY(-10vh); opacity: 0;}
}
</style>
""", unsafe_allow_html=True)

# Floating hearts
for i in range(15):
    st.markdown(
        f"<div class='heart' style='left:{random.randint(0,100)}%; font-size:{random.randint(20,40)}px;'>💖</div>",
        unsafe_allow_html=True
    )

# Music
st.audio("music.mp3", autoplay=True)

# Title
st.markdown("<h1 style='text-align:center; color:hotpink;'>🎉 Happy Birthday 🎉</h1>", unsafe_allow_html=True)
time.sleep(1)
st.markdown("<h1 style='text-align:center; color:pink;'>Angel 💕</h1>", unsafe_allow_html=True)

st.write("")

# Image
image = Image.open("angel.jpg")
st.image(image, caption="✨ The Most Special Person Today ✨", use_container_width=True)

st.write("")
time.sleep(1)

# Birthday note
st.markdown("""
<div style='background-color: rgba(255,255,255,0.1);
padding: 20px;
border-radius: 15px;
color: white;
font-size: 18px;
text-align: center;'>

<b>Happy Birthday, Angel 💖</b><br><br>

Thank you for always being there for me, especially when I had no one else.<br>
You helped me in ways I can never fully explain, and you did it with so much kindness and care.<br><br>

Thank you for talking to me so sweetly, for supporting me, and for helping me even when there was nothing in it for you.<br>
Your presence truly means more to me than you know.<br><br>

<b>Thank you for always being there.</b><br>
Lots of love to you 💕
</div>
""", unsafe_allow_html=True)

st.write("")
st.markdown("<h5 style='text-align:center; color:cyan;'>Made with ❤️ by someone who truly cares</h5>", unsafe_allow_html=True)
