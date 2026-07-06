import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Page Configuration
st.set_page_config(
    page_title="Personal Expense Tracker",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for 2025 Professional UI Design
st.markdown("""
    <style>
    /* General Styling */
    body {
        font-family: 'Inter', sans-serif;
        background-color: #0E1117;
        color: #FFFFFF;
    }
    h1, h2, h3, h4, h5, h6 {
        color: #FFFFFF;
    }
    .stButton button {
        background: linear-gradient(135deg, #6EE7B7, #3B82F6);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 12px 24px;
        font-size: 16px;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    .stButton button:hover {
        transform: scale(1.05);
        box-shadow: 0 4px 15px rgba(59, 130, 246, 0.5);
    }
    .stDataFrame {
        border-radius: 12px;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
        background-color: #1E293B;
    }
    .stSuccess {
        color: #6EE7B7;
    }
    .stWarning {
        color: #EF4444;
    }
    .stHeader {
        color: #3B82F6;
    }
    .stSidebar {
        background-color: #1E293B;
        border-radius: 12px;
        padding: 20px;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
    }
    .stMarkdown {
        color: #FFFFFF;
    }
    /* Neumorphic Design for Inputs */
    .stTextInput input, .stNumberInput input, .stDateInput input, .stSelectbox select {
        background-color: #1E293B;
        color: #FFFFFF;
        border: 1px solid #3B82F6;
        border-radius: 8px;
        padding: 8px;
        font-size: 14px;
    }
    .stTextInput input:focus, .stNumberInput input:focus, .stDateInput input:focus, .stSelectbox select:focus {
        border-color: #6EE7B7;
        box-shadow: 0 0 8px rgba(110, 231, 183, 0.5);
    }
    /* Sidebar Label Styling */
    .sidebar-label {
        font-size: 16px;
        font-weight: 600;
        margin-bottom: 8px;
    }
    .sidebar-label-date {
        color: #6EE7B7; /* Light Green */
    }
    .sidebar-label-category {
        color: #3B82F6; /* Blue */
    }
    .sidebar-label-amount {
        color: #EF4444; /* Red */
    }
    .sidebar-label-description {
        color: #F59E0B; /* Orange */
    }
    /* Total Expenses Styling */
    .total-expenses {
        background: linear-gradient(135deg, #3B82F6, #6EE7B7);
        border-radius: 12px;
        padding: 20px;
        color: white;
        text-align: center;
        margin-bottom: 20px;
        box-shadow: 0 4px 15px rgba(59, 130, 246, 0.5);
    }
    .total-expenses h3 {
        margin: 0;
        font-size: 18px;
        font-weight: 600;
    }
    .total-expenses h2 {
        margin: 0;
        font-size: 32px;
        font-weight: 700;
    }
    </style>
    """, unsafe_allow_html=True)

# Initialize session state for expenses
if 'expenses' not in st.session_state:
    st.session_state.expenses = pd.DataFrame(columns=['Date', 'Category', 'Amount', 'Description'])

# Function to add an expense
def add_expense(date, category, amount, description):
    new_expense = pd.DataFrame([[date, category, amount, description]], columns=st.session_state.expenses.columns)
    st.session_state.expenses = pd.concat([st.session_state.expenses, new_expense], ignore_index=True)
    # Save the updated expenses to a CSV file
    save_recent_expenses()

# Function to save recently added expenses to a CSV file
def save_recent_expenses():
    if os.path.exists('recent_expenses.csv'):
        existing_expenses = pd.read_csv('recent_expenses.csv')
        combined_expenses = pd.concat([existing_expenses, st.session_state.expenses], ignore_index=True)
        combined_expenses.to_csv('recent_expenses.csv', index=False)
    else:
        st.session_state.expenses.to_csv('recent_expenses.csv', index=False)

# Function to load expenses from a file
def load_expenses():
    uploaded_file = st.file_uploader("Choose a file", type=['csv'])
    if uploaded_file is not None:
        st.session_state.expenses = pd.read_csv(uploaded_file)
        st.success("Expenses loaded successfully!")

# Function to save expenses to a file
def save_expenses():
    st.session_state.expenses.to_csv('expenses.csv', index=False)
    st.success("Expenses saved successfully!")

# Function to visualize expenses
def visualize_expenses():
    if not st.session_state.expenses.empty:
        st.subheader("📊 Expense Distribution by Category")
        fig, ax = plt.subplots(figsize=(10, 6))
        sns.barplot(data=st.session_state.expenses, x='Category', y='Amount', ax=ax, palette='viridis')
        plt.xticks(rotation=45)
        plt.xlabel("Category", fontsize=12)
        plt.ylabel("Amount", fontsize=12)
        plt.title("Expense Distribution", fontsize=16)
        st.pyplot(fig)
    else:
        st.warning("No expenses to visualize!")

# Function to generate pie chart
def generate_pie_chart():
    if not st.session_state.expenses.empty:
        category_totals = st.session_state.expenses.groupby('Category')['Amount'].sum()
        fig, ax = plt.subplots(figsize=(5, 5))
        ax.pie(
            category_totals,
            labels=category_totals.index,
            autopct='%1.1f%%',
            startangle=90,
            colors=sns.color_palette('viridis', len(category_totals)),
            textprops={'fontsize': 14}  # Increase font size for labels and percentages
        )
        ax.axis('equal')  # Equal aspect ratio ensures that pie is drawn as a circle.
        return fig
    else:
        return None

# Function to calculate total expenses
def calculate_total_expenses():
    if not st.session_state.expenses.empty:
        return st.session_state.expenses['Amount'].sum()
    else:
        return 0

# Main app layout
col1, col2 = st.columns([3, 1])

with col1:
    # Modern and Professional Title
    st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@700&display=swap');
        .title {
            font-family: 'Poppins', sans-serif;
            font-size: 48px;
            font-weight: 700;
            background: linear-gradient(135deg, #6EE7B7, #3B82F6);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            position: relative;
            display: inline-block;
            animation: float 3s ease-in-out infinite;
        }
        .title::after {
            content: '';
            position: absolute;
            width: 100%;
            height: 4px;
            background: linear-gradient(135deg, #6EE7B7, #3B82F6);
            bottom: -10px;
            left: 0;
            border-radius: 2px;
            animation: underline 3s ease-in-out infinite;
        }
        @keyframes float {
            0%, 100% {
                transform: translateY(0);
            }
            50% {
                transform: translateY(-10px);
            }
        }
        @keyframes underline {
            0%, 100% {
                transform: scaleX(1);
            }
            50% {
                transform: scaleX(1.2);
            }
        }
        </style>
        <h1 class="title">💰 Personal Expense Tracker</h1>
    """, unsafe_allow_html=True)

with col2:
    pie_chart = generate_pie_chart()
    if pie_chart:
        st.pyplot(pie_chart)
    else:
        st.warning("No expenses to display in pie chart!")

st.markdown("---")

# Display total expenses
total_expenses = calculate_total_expenses()
st.markdown(f"""
    <div class="total-expenses">
        <h3>Total Expenses</h3>
        <h2>₹{total_expenses:,.2f}</h2>
    </div>
""", unsafe_allow_html=True)

# Sidebar for adding expenses and file operations
with st.sidebar:
    st.header("➕ Add Expense")
    
    # Date Input
    st.markdown('<p class="sidebar-label sidebar-label-date">📅 Date</p>', unsafe_allow_html=True)
    date = st.date_input("", key="date_input")
    
    # Category Input
    st.markdown('<p class="sidebar-label sidebar-label-category">📂 Category</p>', unsafe_allow_html=True)
    category = st.selectbox("", ['Food', 'Transport', 'Entertainment', 'Utilities', 'Other'], key="category_input")
    
    # Amount Input
    st.markdown('<p class="sidebar-label sidebar-label-amount">💰 Amount</p>', unsafe_allow_html=True)
    amount = st.number_input("", min_value=0.0, format="%.2f", key="amount_input")
    
    # Description Input
    st.markdown('<p class="sidebar-label sidebar-label-description">📝 Description</p>', unsafe_allow_html=True)
    description = st.text_input("", key="description_input")
    
    if st.button('Add Expense', key='add_expense'):
        add_expense(date, category, amount, description)
        st.success("Expense added successfully!")

    st.markdown("---")
    st.header("📂 File Operations")
    if st.button('Save Expenses', key='save_expenses'):
        save_expenses()
    if st.button('Load Expenses', key='load_expenses'):
        load_expenses()

# Display expenses table
st.header("📊 Expenses")
if not st.session_state.expenses.empty:
    st.dataframe(st.session_state.expenses.style.highlight_max(axis=0, color='#6EE7B7'), height=300)
else:
    st.warning("No expenses recorded yet!")

# Visualizations
st.markdown("---")
st.header("📈 Visualizations")
if st.button('Generate Visualizations', key='visualize_expenses'):
    visualize_expenses()