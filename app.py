import streamlit as st

# PAGE CONFIG
st.set_page_config(
    page_title="BioSize Calculator",
    page_icon="🧬",
    layout="centered"
)

# CUSTOM CSS
st.markdown("""
<style>

body {
    background-color: #0f172a;
}

.main {
    background: linear-gradient(
        135deg,
        #0f172a,
        #111827,
        #1e293b
    );
    color: white;
}

.title {
    text-align: center;
    font-size: 50px;
    font-weight: bold;
    color: #38bdf8;
    margin-bottom: 10px;
}

.subtitle {
    text-align: center;
    font-size: 18px;
    color: #cbd5e1;
    margin-bottom: 40px;
}

.stNumberInput label {
    color: white !important;
    font-size: 18px !important;
}

.stButton button {
    width: 100%;
    background: linear-gradient(
        90deg,
        #06b6d4,
        #3b82f6
    );
    color: white;
    border: none;
    border-radius: 12px;
    height: 55px;
    font-size: 18px;
    font-weight: bold;
    transition: 0.3s;
}

.stButton button:hover {
    transform: scale(1.03);
    background: linear-gradient(
        90deg,
        #0284c7,
        #2563eb
    );
}

.result-box {
    background: rgba(255,255,255,0.08);
    padding: 25px;
    border-radius: 20px;
    text-align: center;
    margin-top: 30px;
    border: 1px solid rgba(255,255,255,0.1);
}

.result-text {
    font-size: 35px;
    font-weight: bold;
    color: #4ade80;
}

.formula-box {
    margin-top: 40px;
    padding: 20px;
    border-radius: 15px;
    background: rgba(255,255,255,0.05);
}

.footer {
    margin-top: 60px;
    text-align: center;
    color: #94a3b8;
    font-size: 14px;
}

</style>
""", unsafe_allow_html=True)

# TITLE
st.markdown(
    '<div class="title">🧬 BioSize Calculator</div>',
    unsafe_allow_html=True
)

st.markdown(
    '''
    <div class="subtitle">
    Calculate the real size of microscopic organisms
    using magnification and measured image size
    </div>
    ''',
    unsafe_allow_html=True
)

# INPUTS
image_size = st.number_input(
    "Measured/Image Size (mm)",
    min_value=0.0,
    step=0.1
)

magnification = st.number_input(
    "Magnification (x)",
    min_value=1.0,
    step=1.0
)

# BUTTON
if st.button("Calculate Actual Size"):

    actual_size = image_size / magnification

    st.markdown(
        f"""
        <div class="result-box">
            <div style="font-size:20px;">
                Actual Organism Size
            </div>

            <div class="result-text">
                {actual_size:.4f} mm
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

# FORMULA SECTION
st.markdown(
    '<div class="formula-box">',
    unsafe_allow_html=True
)

st.latex(
    r'''
    \text{Actual Size}
    =
    \frac{\text{Image Size}}
    {\text{Magnification}}
    '''
)

st.markdown(
    '</div>',
    unsafe_allow_html=True
)

# FOOTER
st.markdown(
    '''
    <div class="footer">
    Computational Biology Project • Streamlit App
    </div>
    ''',
    unsafe_allow_html=True
)