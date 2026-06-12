import streamlit as st

st.set_page_config(
    page_title="VerIQ",
    page_icon="🛡️",
    layout="wide"
)

# Title
st.title("🛡️ VerIQ")
st.subheader("Verify Your Field Sales Agent Before They Arrive")

st.markdown("""
### Building Trust Before First Contact

VerIQ helps customers verify the identity of field sales agents, understand the purpose of the visit,
view expected arrival details, check required documents, and make informed decisions before meeting the agent.
""")

st.divider()

# Agent Verification Section
st.header("👤 Agent Verification")

col1, col2 = st.columns(2)

with col1:
    st.image(
        "https://via.placeholder.com/200",
        caption="Verified Agent",
        width=200
    )

with col2:
    st.success("✅ Employer Verified")

    st.write("**Name:** Rahul Sharma")
    st.write("**Employee ID:** EMP10245")
    st.write("**Company:** ABC Insurance Pvt Ltd")
    st.write("**Experience:** 5 Years")
    st.write("**Contact:** +91 XXXXX XXXXX")

st.divider()

# Visit Details
st.header("📅 Visit Details")

col1, col2 = st.columns(2)

with col1:
    st.write("**Date:** 15 June 2026")
    st.write("**Expected Arrival:** 3:00 PM")

with col2:
    st.write("**Estimated Meeting Time:** 30 Minutes")
    st.write("**Purpose:** Insurance Consultation")

st.divider()

# Product Details
st.header("📦 Product Information")

product = st.selectbox(
    "Product Being Discussed",
    [
        "Life Insurance Plan",
        "Health Insurance Plan",
        "Investment Plan"
    ]
)

if product == "Life Insurance Plan":
    st.info(
        "Provides financial protection for your family with flexible premium options and long-term coverage."
    )

elif product == "Health Insurance Plan":
    st.info(
        "Covers hospitalization expenses, emergency care, and cashless treatment at partner hospitals."
    )

elif product == "Investment Plan":
    st.info(
        "Helps build long-term wealth through disciplined investments and professional fund management."
    )

st.divider()

# Documents Required
st.header("📄 Documents Required")

documents = [
    "Government ID Proof",
    "Address Proof",
    "Passport-size Photograph",
    "Income Proof"
]

for doc in documents:
    st.checkbox(doc, disabled=True)

st.divider()

# Customer Decision
st.header("🤝 Customer Decision")

decision = st.radio(
    "Would you like to proceed with this agent visit?",
    ["Accept Visit", "Decline Visit"]
)

if decision == "Accept Visit":
    st.success("✅ Visit Confirmed")
else:
    st.error("❌ Visit Declined")
    reason = st.text_area(
        "Reason for Declining (Optional)"
    )

st.divider()

# Agent Rating
st.header("⭐ Rate This Agent")

rating = st.slider(
    "Select Rating",
    min_value=1,
    max_value=5,
    value=5
)

feedback = st.text_area(
    "Additional Feedback"
)

if st.button("Submit Rating"):
    st.balloons()
    st.success(
        f"Thank you! You rated Rahul Sharma {rating}/5 stars."
    )

    if feedback:
        st.write("**Your Feedback:**")
        st.write(feedback)

st.divider()

# Final Verification
if st.button("Verify Agent Identity"):
    st.success("✅ Identity Successfully Verified")
    st.balloons()

    st.write("### Verification Summary")
    st.write("✔ Agent authenticated by employer")
    st.write("✔ Visit details confirmed")
    st.write("✔ Product information provided")
    st.write("✔ Customer prepared with required documents")