
import streamlit as st
from calculator import calculate

# Page Configuration
st.set_page_config(
    page_title="Windows Calculator",
    page_icon="🧮",
    layout="centered"
)

# Session State
if "display" not in st.session_state:
    st.session_state.display = ""

if "error" not in st.session_state:
    st.session_state.error = ""

# Custom CSS
st.markdown("""
<style>
.stApp {
    background: #171717;
    color: white;
}

.block-container {
    max-width: 480px;
    padding-top: 2rem;
}

h1 {
    text-align: center;
    color: white;
}

div.stButton > button {
    width: 100%;
    height: 65px;
    border-radius: 8px;
    background-color: #303030;
    color: white;
    border: 1px solid #454545;
    font-size: 22px;
    font-weight: 500;
}

div.stButton > button:hover {
    background-color: #505050;
    border-color: #777777;
    color: white;
}

div.stButton > button:focus {
    border: 1px solid #60a5fa;
    color: white;
}

input {
    background-color: #252525 !important;
    color: white !important;
    font-size: 30px !important;
    text-align: right !important;
    border: 1px solid #444 !important;
}
</style>
""", unsafe_allow_html=True)


# Calculator Functions

def append_value(value):
    st.session_state.display += value
    st.session_state.error = ""


def clear():
    st.session_state.display = ""
    st.session_state.error = ""


def backspace():
    st.session_state.display = st.session_state.display[:-1]
    st.session_state.error = ""


def calculate_result():
    expression = st.session_state.display

    if not expression:
        return

    result = calculate(expression)

    if result in ("Cannot divide by zero!", "Invalid Expression"):
        st.session_state.error = result
    else:
        st.session_state.display = result
        st.session_state.error = ""


# Keyboard Input
def keyboard_calculate():
    calculate_result()


# Calculator UI

st.title("🧮 Calculator")
st.caption("Standard Calculator")

# Display
st.text_input(
    "Display",
    key="display",
    placeholder="0",
    label_visibility="collapsed",
    on_change=keyboard_calculate
)

if st.session_state.error:
    st.error(st.session_state.error)

st.write("")

# First Row
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.button("C", on_click=clear, use_container_width=True)

with col2:
    st.button("⌫", on_click=backspace, use_container_width=True)

with col3:
    st.button("(", on_click=append_value, args=("(",), use_container_width=True)

with col4:
    st.button(")", on_click=append_value, args=(")",), use_container_width=True)

# Second Row
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.button("7", on_click=append_value, args=("7",), use_container_width=True)

with col2:
    st.button("8", on_click=append_value, args=("8",), use_container_width=True)

with col3:
    st.button("9", on_click=append_value, args=("9",), use_container_width=True)

with col4:
    st.button("÷", on_click=append_value, args=("/",), use_container_width=True)

# Third Row
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.button("4", on_click=append_value, args=("4",), use_container_width=True)

with col2:
    st.button("5", on_click=append_value, args=("5",), use_container_width=True)

with col3:
    st.button("6", on_click=append_value, args=("6",), use_container_width=True)

with col4:
    st.button("×", on_click=append_value, args=("*",), use_container_width=True)

# Fourth Row
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.button("1", on_click=append_value, args=("1",), use_container_width=True)

with col2:
    st.button("2", on_click=append_value, args=("2",), use_container_width=True)

with col3:
    st.button("3", on_click=append_value, args=("3",), use_container_width=True)

with col4:
    st.button("-", on_click=append_value, args=("-",), use_container_width=True)

# Fifth Row
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.button("0", on_click=append_value, args=("0",), use_container_width=True)

with col2:
    st.button(".", on_click=append_value, args=(".",), use_container_width=True)

with col3:
    st.button("=", on_click=calculate_result, use_container_width=True)

with col4:
    st.button("+", on_click=append_value, args=("+",), use_container_width=True)


