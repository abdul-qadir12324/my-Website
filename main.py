import streamlit as st
from datetime import date

# 🔽 YAHAN CHANGE KARO
wife_name = "kashaf"          # <-- Yahan apni future wife ka naam likho
birthday_date = date(2026, 1 , 17 )  # <-- YYYY, MM, DD format

# Set page configuration
st.set_page_config(
    page_title=f"Happy Birthday {wife_name} ❤️",
    page_icon="🎂",
    layout="centered"  # Better for mobile viewing
)

# Enhanced CSS styling with romantic theme
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Dancing+Script:wght@700&family=Poppins:wght@400;600&display=swap');

    .main {
        background: linear-gradient(135deg, #ffafbd, #ffc3a0, #ffd8cb);
        min-height: 100vh;
        padding: 20px;
    }

    /* Mobile responsiveness */
    @media screen and (max-width: 768px) {
        .main {
            padding: 10px;
        }

        .title {
            font-size: 35px !important;
        }

        .subtitle {
            font-size: 20px !important;
        }

        .card, .heart-card {
            padding: 20px !important;
        }

        .button-style {
            width: 100%;
            padding: 15px;
        }
    }

    .title {
        text-align: center;
        font-size: 50px;
        color: #8b008b;
        font-family: 'Dancing Script', cursive;
        margin-bottom: 20px;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.2);
    }

    .subtitle {
        text-align: center;
        font-size: 24px;
        color: #d63384;
        font-family: 'Poppins', sans-serif;
        margin-bottom: 30px;
    }

    .card {
        background: linear-gradient(135deg, #ffc0cb, #ffafbd);
        padding: 30px;
        border-radius: 20px;
        box-shadow: 0 8px 25px rgba(0,0,0,0.15);
        border: 2px solid #ffb6c1;
        margin: 20px 0;
    }

    .heart-card {
        background: linear-gradient(135deg, #ff6b6b, #ff8e8e);
        padding: 30px;
        border-radius: 20px;
        box-shadow: 0 8px 25px rgba(0,0,0,0.2);
        border: 2px solid #ff1493;
        color: white;
        text-align: center;
        margin: 20px 0;
    }

    .caption {
        font-style: italic;
        font-size: 18px;
        color: #663399;
        text-align: center;
        font-family: 'Poppins', sans-serif;
        margin: 15px 0;
    }

    .button-style {
        background: linear-gradient(45deg, #ff69b4, #ff1493);
        color: white;
        border: none;
        padding: 12px 25px;
        border-radius: 25px;
        font-size: 16px;
        cursor: pointer;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(255, 105, 180, 0.4);
    }

    .button-style:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(255, 105, 180, 0.6);
    }

    .love-message {
        text-align: center;
        font-size: 22px;
        color: #d63384;
        font-family: 'Dancing Script', cursive;
        margin: 20px 0;
    }

    .footer {
        text-align: center;
        color: #8b008b;
        font-size: 16px;
        margin-top: 30px;
        font-family: 'Poppins', sans-serif;
    }
    </style>
    """,
    unsafe_allow_html=True
)


st.markdown(
    f"<div class='title'>💖 Happy Birthday My Dear Future Wife {wife_name} 💖</div>",
    unsafe_allow_html=True
)

st.markdown(
    f"<div class='subtitle'>A beautiful beginning to a beautiful journey</div>",
    unsafe_allow_html=True
)

# Romantic caption
st.markdown(
    f"""
    <div class='caption'>
    "❤️ From your future husband, a small gift made with sincerity and love, especially for you_{wife_name} ❤️"
    <br>
    "Today is your birthday, and although our relationship is only two months old,
in this short time you have already become a very special part of my life."
    </div>
    """,
    unsafe_allow_html=True
)

# Heart card with romantic message
st.markdown(
    f"""
    <div class='heart-card'>
    <h3>✨ My Dearest {wife_name} ✨</h3>
    <P>I don't know whether I am the best for you or not, but for me, you are the best in every way.<p>
    <p>On this special day, I simply want you to know, that I truly value you.</p>
    <p>I respect you deeply.</p>
    <p>You are my dream come true.</p>
    <p>I cherish every moment we share together, and I look forward to building a beautiful future with you.</p>
    <p>And I take this new relationship very seriously.</p>
    </div>
    """,
    unsafe_allow_html=True
)

# Personalized birthday message
st.markdown(
    f"""
    <div class='card'>
    <h3 style='color: #000000; text-align: center; font-weight: bold; text-shadow: 2px 2px 4px rgba(0,0,0,0.3);'>A Special Message Just For You</h3>
    <p style='color: #000000;'>Today, {birthday_date.strftime('%d %B %Y')}, marks another year of blessings as the world became more beautiful when you were born 🌸</p>

    <p style='color: #000000;'>My dearest {wife_name}, you are the melody in my silence, the light in my darkness,
    and the rhythm of my heartbeat. Your presence in my life has painted colors in places I thought were gray.</p>

    <p style='color: #000000;'>I do not claim to be perfect, but I promise that I will always be sincere with you and in our journey together.
    I will stand by your side with honesty and respect, and I will carry this relationship forward with love and commitment.
    You are not just my future wife, but the most beautiful reality of this new chapter of my life.</p>

    <p style='color: #000000;'>I promise to always respect you, support you, protect you, and love you with every fiber of my being.
    You are not just my future wife, but my best friend, my confidant, and my soulmate.</p>

    <p style='color: #000000;'><b>With all my respect and growing love 💕</b></p>

    <p style='color: #000000;'><b>From your devoted future husband 💍</b></p>
    </div>
    """,
    unsafe_allow_html=True
)

# Additional romantic sections
st.markdown(
    f"""
    <div class='card'>
    <h3 style='color: #000000; text-align: center; font-weight: bold; text-shadow: 2px 2px 4px rgba(0,0,0,0.3);'>Why You're Special</h3>
    <ul style='font-size: 16px; color: #000000;'>
        <li>My future wife, you are the part of my life that lights up every single day 🌞✨</li>
        <li>I promise to cherish you with love and respect every single moment 💖🤝</li>
        <li>You are the most beautiful answer to all my prayers 🙏💫</li>
        <li>You are not just my future wife, but my every happiness and my peace 🌸💌</li>
        <li>You are the most beautiful part of my future, and I will always stay by your side 💍❤️</li>
    </ul>
    </div>
    """,
    unsafe_allow_html=True
)

# Interactive surprise button
col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    if st.button("💝 Click for a Special Message 💝", key="surprise_button"):
        st.balloons()
        st.success("🎉 Happy Birthday to the most amazing woman in the world! 🎉")

        st.markdown(
            """
            <div class='heart-card'>
            <h3>💕 My Promise to You 💕</h3>
            <p>I promise to love you through every season of life,</p>
            <p>To stand by you in times of joy and sorrow,</p>
            <p>To cherish every moment we share together,</p>
            <p>To make you feel loved, valued, and appreciated every single day.</p>
            <p>Happy Birthday, my love! May this year bring you endless happiness. 💖</p>
            </div>
            """,
            unsafe_allow_html=True
        )

# Footer with romantic message
st.markdown(
    f"""
    <div class='footer'>
    🌸 May Allah fill your life with peace, happiness, and countless blessings.
    May this new year bring you everything your heart deserves 🌸<br>
    <br>
    💕 Happy Birthday, my love! 💕
    </div>
    """,
    unsafe_allow_html=True
)