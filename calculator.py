
import streamlit as st

# Page settings
st.set_page_config(
    page_title="Smart Calculator",
    page_icon="🧮",
    layout="centered"
)

# Custom design
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #eee8ff, #f8f5ff);
}

.block-container {
    max-width: 600px;
    padding: 2rem 1rem;
}

h1 {
    color: #7138C9;
    text-align: center;
}

.stButton button {
    background-color: #7138C9;
    color: white;
    border-radius: 12px;
    height: 48px;
    font-weight: bold;
    width: 100%;
}

.stButton button:hover {
    background-color: #5426A8;
    color: white;
}

.result-box {
    background: white;
    border: 2px solid #CBB5F5;
    border-radius: 15px;
    padding: 20px;
    text-align: center;
    margin-top: 15px;
}

.result-box h2 {
    color: #7138C9;
    font-size: 30px;
}

.footer {
    text-align: center;
    color: gray;
    margin-top: 30px;
}

@media (max-width: 600px) {
    .block-container {
        padding: 1rem 0.7rem;
    }

    h1 {
        font-size: 28px;
    }
}
</style>
""", unsafe_allow_html=True)


# App heading
st.title("🧮 Smart Calculator")

st.markdown(
    "<p style='text-align:center;color:gray;'>"
    "Your Everyday Calculator ✨</p>",
    unsafe_allow_html=True
)

st.divider()

# First number
st.subheader("First Number")

num1 = st.number_input(
    "Enter first number",
    value=0.0,
    key="number1"
)

# Select operation
st.subheader("Choose Operation")

operation = st.radio(
    "Select calculation",
    ["+", "-", "×", "÷"],
    horizontal=True
)

# Second number
st.subheader("Second Number")

num2 = st.number_input(
    "Enter second number",
    value=0.0,
    key="number2"
)

# Calculate button
if st.button("✨ Calculate"):

    if operation == "+":
        result = num1 + num2

    elif operation == "-":
        result = num1 - num2

    elif operation == "×":
        result = num1 * num2

    elif operation == "÷":

        if num2 == 0:
            st.error("Cannot divide by zero!")
            result = None
        else:
            result = num1 / num2

    # Display result
    if result is not None:

        st.markdown(
            f"""
            <div class="result-box">
                <p>🎉 YOUR RESULT</p>
                <h2>{result:g}</h2>
            </div>
            """,
            unsafe_allow_html=True
        )

# Clear button
if st.button("🔄 Clear"):

    st.session_state.number1 = 0.0
    st.session_state.number2 = 0.0
    st.rerun()

# Footer
st.markdown(
    "<p class='footer'>Made with ❤️ using Python & Streamlit</p>",
    unsafe_allow_html=True
)

