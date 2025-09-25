import random
import streamlit as st

# To add a name to the list
def add_name():
    if st.session_state.name_input and st.session_state.name_input not in st.session_state.names_list:
        st.session_state.names_list.append(st.session_state.name_input)
        st.session_state.name_input = ""
        
# To clear all names from the list
def clear_names():
    st.session_state.names_list = []
    st.session_state.name_input = ""
    
# To generate a random order
def generate_random_order():
    if st.session_state.names_list:
        random_names = st.session_state.names_list.copy()
        random.shuffle(random_names)
        return random_names
    return []

# UI
# Configure the page
st.set_page_config(
    page_title="Random Order Generator",
    page_icon="🎲",
    layout="wide"
)

# Session for names
if 'names_list' not in st.session_state:
    st.session_state.names_list = []
if 'name_input' not in st.session_state:
    st.session_state.name_input = ""

# Sidebar for input
st.sidebar.header("Add Names")

# Text input for adding names
new_name = st.sidebar.text_input("Enter a name:", key="name_input")

# Add name button
if st.sidebar.button("Add Name", on_click=add_name):
    if new_name in st.session_state.names_list:
        st.sidebar.warning("Name already exists!")
    elif not new_name:
        st.sidebar.warning("Please enter a name!")
    else:
        st.sidebar.success(f"Added: {new_name}")

# Display current names in sidebar
if st.session_state.names_list:
    st.sidebar.subheader("Current Names:")
    for i, name in enumerate(st.session_state.names_list, 1):
        st.sidebar.write(f"{i}. {name}")

# Clear all names button
if st.sidebar.button("Clear All Names", on_click=clear_names):
    st.sidebar.success("All names cleared!")
    
# Main area
st.title("🎲 Random Order Generator")

# Create two columns for layout
col1, col2 = st.columns(2)

with col1:
    st.header("Input Names")
    if st.session_state.names_list:
        st.write("Names added:")
        for name in st.session_state.names_list:
            st.write(f"• {name}")
    else:
        st.write("No names added yet. Use the sidebar to add names!")

with col2:
    st.header("Random Order")
    
    # Generate random order button
    if st.button("🎲 Generate Random Order", type="primary"):
        random_names = generate_random_order()
        if random_names:
            st.write("**Randomly ordered names:**")
            for i, name in enumerate(random_names, 1):
                st.write(f"{i}. {name}")
        else:
            st.warning("Please add some names first!")