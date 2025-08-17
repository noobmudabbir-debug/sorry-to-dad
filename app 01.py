import streamlit as st

# Page config
st.set_page_config(page_title="Apology to Dad", page_icon="🙏", layout="centered")

# Title with emoji
st.title("🙏 Sorry Dad 🙏")

# Main heartfelt message
st.markdown(
    """
    <div style="text-align:center; font-size:22px; line-height:1.8; color:#444;">
        😔 Dear Dad,<br><br>
        I am really sorry from the bottom of my heart. 💔<br>
        Please forgive me for my mistakes. 🙏<br><br>
        It's my promise 🌹 I will never repeat them again ✨<br>
        You mean the world to me 🌍❤️<br><br>
        I want to make you proud every single day 🌟<br>
        Thank you for always being there for me 🤗<br><br>
        I love you, Dad ❤️👨‍👧
    </div>
    """,
    unsafe_allow_html=True
)

# Add some spacing
st.write("")

# A final big heart
st.markdown("<h1 style='text-align:center; color:red;'>❤️❤️❤️</h1>", unsafe_allow_html=True)
