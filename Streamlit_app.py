import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import pickle

# =========================
# PAGE CONFIGURATION
# =========================
st.set_page_config(
    page_title="Udemy Course Popularity Predictor",
    page_icon="🎓",
    layout="wide"
)

# =========================
# LOAD SAVED OBJECTS
# =========================
model = pickle.load(open("model.pkl", "rb"))
eval_df = pickle.load(open("evaluation_data.pkl", "rb"))
features = pickle.load(open("features.pkl", "rb"))

# =========================
# CUSTOM STYLING (MORE COLORFUL)
# =========================
st.markdown("""
<style>
/* Main background */
.main {
    background: linear-gradient(to right, #fdfbfb, #ebedee);
}

/* Title */
h1 {
    color: #0d47a1;
    text-align: center;
    font-weight: 800;
}

/* Subtitles */
h3, h4 {
    color: #1565c0;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(to bottom, #1e3c72, #2a5298);
    color: white;
}

/* Sidebar text */
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] span,
section[data-testid="stSidebar"] div {
    color: white !important;
}

/* Button */
.stButton>button {
    background: linear-gradient(to right, #00c6ff, #0072ff);
    color: white;
    font-size: 18px;
    border-radius: 12px;
    padding: 12px 25px;
    border: none;
    transition: 0.3s;
}

.stButton>button:hover {
    transform: scale(1.05);
    background: linear-gradient(to right, #0072ff, #00c6ff);
}

/* Prediction box */
.pred-box {
    background: linear-gradient(to right, #43cea2, #185a9d);
    padding: 25px;
    border-radius: 15px;
    color: white;
    text-align: center;
    font-size: 26px;
    font-weight: bold;
    box-shadow: 0px 5px 15px rgba(0,0,0,0.2);
}

/* Info box */
.info-box {
    background-color: #e3f2fd;
    padding: 15px;
    border-radius: 10px;
    color: #0d47a1;
}
</style>
""", unsafe_allow_html=True)


# =========================
# APP HEADER
# =========================
st.markdown("<h1>🎓 Udemy Course Popularity Predictor</h1>", unsafe_allow_html=True)
st.markdown(
    "<center style='color:#607d8b;'>"
    "<b>BY SHANTANU DESHMUKH</b>"
    "</center>",
    unsafe_allow_html=True
)
st.markdown(
    "<center style='font-size:18px;color:#37474f;'>"
    "Predict the number of subscribers using Machine Learning</center>",
    unsafe_allow_html=True
)

st.markdown("---")

# =========================
# SIDEBAR INPUTS
# =========================
st.sidebar.markdown("## 🎛 Course Configuration")

is_paid = st.sidebar.selectbox(
    "💳 Course Type",
    options=[0, 1],
    format_func=lambda x: "Paid" if x == 1 else "Free"
)

rating = st.sidebar.slider(
    "⭐ Course Rating",
    min_value=0.0,
    max_value=5.0,
    value=4.0,
    step=0.1
)

num_reviews = st.sidebar.number_input(
    "📝 Number of Reviews",
    min_value=0,
    value=100
)

num_lectures = st.sidebar.number_input(
    "📚 Number of Lectures",
    min_value=0,
    value=30
)

num_practice_tests = st.sidebar.number_input(
    "🧪 Practice Tests",
    min_value=0,
    value=0
)

discount_price = st.sidebar.number_input(
    "💸 Discounted Price ($)",
    min_value=0.0,
    value=10.0
)

original_price = st.sidebar.number_input(
    "💰 Original Price ($)",
    min_value=0.0,
    value=50.0
)

# =========================
# CREATE INPUT DATAFRAME
# =========================
input_data = pd.DataFrame([[
    is_paid,
    rating,
    num_reviews,
    num_lectures,
    num_practice_tests,
    discount_price,
    original_price
]], columns=features)

input_array = input_data.values

# =========================
# MAIN PANEL
# =========================
st.markdown("### 📌 Course Input Summary")
st.dataframe(input_data, use_container_width=True)

# =========================
# PREDICTION
# =========================
result_container = st.empty()

if st.button("🔮 Predict Subscribers"):
    
    prediction = model.predict(input_array)[0]

    with result_container.container():
        st.markdown(
            f"""
            <div class="pred-box">
                📊 Estimated Subscribers<br>
                {int(prediction):,}
            </div>
            """,
            unsafe_allow_html=True
        )

    # =========================
    # MODEL PERFORMANCE PLOT
    # =========================
    st.markdown("## 📊 Model Performance: Actual vs Predicted")

    fig, ax = plt.subplots(figsize=(8, 5))

    ax.scatter(
        eval_df["Actual"],
        eval_df["Predicted"],
        alpha=0.5
    )

    ax.plot(
        [eval_df["Actual"].min(), eval_df["Actual"].max()],
        [eval_df["Actual"].min(), eval_df["Actual"].max()],
        linestyle="--"
    )

    ax.set_xlabel("Actual Subscribers")
    ax.set_ylabel("Predicted Subscribers")
    ax.set_title("Actual vs Predicted Subscribers")

    st.pyplot(fig)


st.markdown(
        """
        <div class="info-box">
        ℹ️ This prediction is based on historical Udemy Finance & Accounting course data.
        Actual performance may vary depending on market trends and course quality.
        </div>
        """,
        unsafe_allow_html=True
    )

# =========================
# FOOTER
# =========================
st.markdown("---")
st.markdown(
    "<center style='color:#607d8b;'>"
    "Developed with ❤️ using Machine Learning & Streamlit "
    "</center>",
    unsafe_allow_html=True
)

