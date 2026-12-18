
import streamlit as st
import joblib

# Page configuration
st.set_page_config(
    page_title="Mail Spam Detection",
    page_icon="📩",
    layout="wide"
)

# Load trained model and vectorizer
@st.cache_resource
def load_files():
    model = joblib.load("spam_model.pkl")
    vectorizer = joblib.load("tfidf_vectorizer.pkl")
    return model, vectorizer

model, vectorizer = load_files()

# Custom CSS
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #050b1c, #0c1429);
    color: #f5f7ff;
}

header, footer {
    visibility: hidden;
}

.block-container {
    max-width: 1150px;
    padding-top: 2.5rem;
}

.hero {
    text-align: center;
    margin-bottom: 38px;
}

.badge {
    display: inline-block;
    background: #19243a;
    border: 1px solid #34425c;
    color: #a9e8d1;
    padding: 9px 20px;
    border-radius: 30px;
    font-size: 13px;
    margin-bottom: 15px;
}

.hero h1 {
    color: #ffffff;
    font-size: 38px;
    font-weight: 800;
    margin: 0;
}

.hero p {
    color: #9ba9c3;
    font-size: 14px;
    margin-top: 12px;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(20, 29, 49, 0.65);
    border: 1px solid #293650;
    border-radius: 14px;
    padding: 18px;
}

h3 {
    color: #f5f7ff !important;
}

.stTextArea textarea {
    background: #050d20 !important;
    color: white !important;
    border: 1px solid #35435e !important;
    border-radius: 7px !important;
    min-height: 145px;
}

.stTextArea label {
    color: #c5cee0 !important;
}

.stButton button {
    background: linear-gradient(90deg, #6545ed, #00c99a);
    color: white;
    border: none;
    border-radius: 7px;
    font-weight: bold;
    padding: 10px 25px;
}

.stButton button:hover {
    border: 1px solid #ffffff;
    color: white;
}

.result {
    padding: 14px;
    margin-top: 12px;
    border-radius: 8px;
    text-align: center;
    font-weight: bold;
    background: #10312f;
    color: #75e6b1;
    border: 1px solid #17534a;
}

.spam {
    background: #3b202a;
    color: #ff9aa9;
    border: 1px solid #713444;
}

.waiting {
    background: #17243a;
    color: #a9b8d3;
    border: 1px solid #34425c;
}

div[data-testid="stAlert"] {
    background: #17243a;
}
</style>
""", unsafe_allow_html=True)

# Heading
st.markdown("""
<div class="hero">
    <div class="badge">🛡️ Secure & Fast Analysis</div>
    <h1>Mail Spam Detection</h1>
    <p>
        Analyze your email messages instantly.
        Detect spam with Machine Learning.
    </p>
</div>
""", unsafe_allow_html=True)

# Main layout
left, right = st.columns([1.55, 1], gap="large")

with left:
    with st.container(border=True):
        st.markdown("### 📥 Analyze Message")
        st.write("Paste your message below to get an instant prediction.")

        with st.form("spam_form"):
            message = st.text_area(
                "Message",
                placeholder="Enter or paste your email message here..."
            )

            submitted = st.form_submit_button(
                "➤  Get Prediction",
                use_container_width=False
            )

        if submitted:
            if message.strip():
                transformed = vectorizer.transform([message])
                prediction = model.predict(transformed)[0]

                if prediction == 1:
                    st.session_state["result"] = "Spam"
                else:
                    st.session_state["result"] = "Ham"
            else:
                st.warning("Please enter a message first.")

with right:
    with st.container(border=True):
        st.markdown("### Analysis Result")

        if "result" in st.session_state:
            result = st.session_state["result"]

            if result == "Spam":
                st.markdown(
                    '<div class="result spam">⚠️ Naive Bayes: Spam</div>',
                    unsafe_allow_html=True
                )
                st.write("This message has been classified as spam.")
            else:
                st.markdown(
                    '<div class="result">✓ Naive Bayes: Ham</div>',
                    unsafe_allow_html=True
                )
                st.write("This message has been classified as legitimate.")

        else:
            st.markdown(
                '<div class="result waiting">Your prediction will appear here.</div>',
                unsafe_allow_html=True
            )

# Footer
st.markdown("""
<div style="text-align:center; color:#687994; margin-top:35px;
font-size:12px;">
    Mail Spam Detection | Machine Learning Project
</div>
""", unsafe_allow_html=True)
