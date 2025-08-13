import streamlit as st

# Page config
st.set_page_config(page_title="Trip Cost Planner", page_icon="🧳")

# Title & intro
st.title("Trip Cost Planner")
st.markdown("""
**Planning a trip?**  
Find out how much money you might need for your adventure!
""")

# Inputs
destination = st.text_input("Enter your destination")
days = st.number_input("Number of days", min_value=1)
daily_budget = st.number_input("Your daily budget (in your currency)", min_value=0)

# Output
if destination:
    total_cost = days * daily_budget
    st.subheader("Trip Summary")
    st.markdown(f"""
    **Destination:** *{destination}*  
    **Duration:** {days} days  
    **Estimated Total Cost:** **{total_cost}**  
    """)
