import streamlit as st
import random
import base64

st.set_page_config(page_title="Happy Birthday My Love ❤️", page_icon="❤️", layout="centered")

# fungsi background image
def set_bg(image_file):
    with open(image_file, "rb") as f:
        data = f.read()
    encoded = base64.b64encode(data).decode()

    page_bg = f"""
    <style>
    .stApp {{
        background-image: url("data:image/jpg;base64,{encoded}");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }}
    </style>
    """

    st.markdown(page_bg, unsafe_allow_html=True)

# panggil background
set_bg("backgroundd.jpeg")


# CSS tambahan
st.markdown("""
<style>

.title{
font-size:60px;
text-align:center;
color:white;
text-shadow:0 0 20px #ff4b6e;
font-weight:bold;
}

.message{
font-size:22px;
text-align:center;
line-height:1.8;
color:white;
}

.love{
font-size:24px;
line-height:1.9;
color:white;
text-align:center;
margin-top:20px;
background:rgba(0,0,0,0.4);
padding:20px;
border-radius:15px;
}

.final{
font-size:32px;
color:#ff4b6e;
font-weight:bold;
text-align:center;
margin-top:30px;
}

/* animasi hati */

.heart{
position: fixed;
bottom: -20px;
font-size: 28px;
animation: float 8s linear infinite;
}

@keyframes float{
0%{transform:translateY(0);opacity:1;}
100%{transform:translateY(-120vh);opacity:0;}
}

img{
border-radius:20px;
box-shadow:0px 10px 30px rgba(0,0,0,0.5);
}

</style>
""", unsafe_allow_html=True)


# Judul
st.markdown('<div class="title">🎂 Happy Birthday My Love 🎂</div>', unsafe_allow_html=True)

st.write("")

st.markdown("""
<div class="message">
Aku punya sesuatu yang ingin aku sampaikan...  
tapi kamu harus menekan tombol ini dulu ❤️
</div>
""", unsafe_allow_html=True)

st.write("")


if st.button("Klik untuk melihat isi hatiku ❤️"):

    hearts = ""

    for i in range(120):
        left = random.randint(0,100)
        size = random.randint(20,40)
        duration = random.randint(4,10)

        hearts += f"""
        <div class="heart"
        style="left:{left}%; font-size:{size}px; animation-duration:{duration}s;">
        ❤️
        </div>
        """

    st.markdown(hearts, unsafe_allow_html=True)

    # foto muncul setelah klik
    col1, col2, col3 = st.columns([1,2,1])
    with col2:
        st.image("foto.jpeg", caption="Kenangan kita ❤️", width=350)

    st.markdown("""
    <div class="love">

    Hari ini adalah hari yang sangat spesial...  
    karena seseorang yang sangat berharga dalam hidupku lahir ke dunia ini.  

    Aku bersyukur dari sekian banyak kemungkinan di dunia ini,  
    kita dipertemukan dan bisa saling mengenal.  

    Terima kasih sudah hadir dalam hidupku.  
    Terima kasih sudah menjadi tempat pulang ketika dunia terasa lelah.  

    Mungkin aku tidak selalu menjadi orang yang sempurna untukmu,  
    mungkin aku masih sering membuatmu kesal,  
    tapi percayalah…  

    tidak pernah sedikit pun hatiku berhenti mencintaimu.  

    Senyummu selalu menjadi alasan bahagiaku.  
    Hadirmu selalu membuat hariku terasa lebih berarti.  

    Di hari ulang tahunmu ini,  
    aku hanya ingin kamu tahu satu hal sederhana...  

    aku ingin tetap berjalan bersamamu,  
    hari ini, besok, dan selama yang Tuhan izinkan.

    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="final">
    Happy Birthday Sayangku ❤️  
    Aku mencintaimu lebih dari yang bisa dijelaskan dengan kata-kata.
    </div>
    """, unsafe_allow_html=True)