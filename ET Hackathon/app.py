import streamlit as st
import matplotlib.pyplot as plt

# Page Config
st.set_page_config(page_title="FinMate AI", layout="wide")

# Sidebar Navigation
menu = st.sidebar.radio("📌 Navigation", ["Dashboard", "Planner", "Chatbot"])

# ---------------- DASHBOARD ---------------- #
if menu == "Dashboard":
    st.title("💰 FinMate AI - Personal Finance Mentor")

    st.markdown("## 🧠 Financial Health Analysis")

    col1, col2 = st.columns(2)

    with col1:
        income = st.number_input("Monthly Income (₹)", min_value=0)
        savings = st.number_input("Current Savings (₹)", min_value=0)
        investments = st.number_input("Total Investments (₹)", min_value=0)

    with col2:
        expenses = st.number_input("Monthly Expenses (₹)", min_value=0)
        debt = st.number_input("Total Debt (₹)", min_value=0)
        insurance = st.selectbox("Do you have insurance?", ["Yes", "No"])

    if st.button("Analyze Financial Health"):

        # Score Calculation
        score = 0

        if income > 0:
            savings_ratio = (income - expenses) / income
        else:
            savings_ratio = 0

        if savings_ratio > 0.3:
            score += 30
        elif savings_ratio > 0.1:
            score += 20
        else:
            score += 10

        if income > 0:
            debt_ratio = debt / income
        else:
            debt_ratio = 0

        if debt_ratio < 1:
            score += 20
        elif debt_ratio < 3:
            score += 10

        if savings > expenses * 6:
            score += 20
        elif savings > expenses * 3:
            score += 10

        if investments > 0:
            score += 15

        if insurance == "Yes":
            score += 15

        # Display Metrics
        st.markdown("### 📊 Results")
        col3, col4, col5 = st.columns(3)

        col3.metric("💰 Income", f"₹{income}")
        col4.metric("💸 Expenses", f"₹{expenses}")
        col5.metric("📈 Score", f"{score}/100")

        st.progress(score / 100)

        if score > 75:
            st.success("Excellent Financial Health")
        elif score > 50:
            st.warning("Average Financial Health")
        else:
            st.error("Needs Improvement")

        # AI Advice
        st.markdown("### 🤖 AI Financial Advice")

        advice = []

        if savings_ratio < 0.2:
            advice.append("Increase your savings rate.")

        if insurance == "No":
            advice.append("Consider getting health insurance.")

        if investments == 0:
            advice.append("Start investing in SIP or mutual funds.")

        if debt > income:
            advice.append("Reduce your debt burden.")

        if len(advice) == 0:
            advice.append("You are doing great! Keep it up.")

        for a in advice:
            st.write("✔️", a)

    # Expense Chart
    st.markdown("## 📊 Expense Breakdown")

    food = st.number_input("Food Expense", min_value=0)
    rent = st.number_input("Rent Expense", min_value=0)
    travel = st.number_input("Travel Expense", min_value=0)
    others = st.number_input("Other Expense", min_value=0)

    if st.button("Show Expense Chart"):
        labels = ["Food", "Rent", "Travel", "Others"]
        values = [food, rent, travel, others]

        fig, ax = plt.subplots()
        ax.pie(values, labels=labels, autopct='%1.1f%%')
        st.pyplot(fig)

# ---------------- PLANNER ---------------- #
elif menu == "Planner":
    st.title("📈 Financial Goal Planner")

    goal = st.number_input("Enter Goal Amount (₹)", min_value=0)
    years = st.number_input("Time (Years)", min_value=1)

    rate = 0.12

    if goal > 0:
        months = years * 12
        r = rate / 12

        sip = goal * r / ((1 + r)**months - 1)

        st.success(f"💰 Monthly SIP Required: ₹{int(sip)}")

        # Growth Chart
        values = []
        total = 0

        for i in range(months):
            total = total * (1 + r) + sip
            values.append(total)

        fig, ax = plt.subplots()
        ax.plot(values)
        ax.set_title("Investment Growth")
        st.pyplot(fig)

# ---------------- CHATBOT ---------------- #
elif menu == "Chatbot":
    st.title("🤖 AI Finance Assistant")

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    def chatbot_response(query):
        query = query.lower()

        if "save" in query:
            return "Try to save at least 20% of your income."

        elif "invest" in query:
            return "Start SIP in mutual funds for long-term growth."

        elif "tax" in query:
            return "Use Section 80C options like ELSS to save tax."

        elif "debt" in query:
            return "Clear high-interest debt first."

        elif "insurance" in query:
            return "Health insurance is essential for financial safety."

        elif "budget" in query:
            return "Follow 50-30-20 rule: Needs-Wants-Savings."

        else:
            return "Ask about savings, investment, tax, or planning."

    user_query = st.text_input("Ask your question:")

    if user_query:
        response = chatbot_response(user_query)
        st.session_state.chat_history.append(("You", user_query))
        st.session_state.chat_history.append(("AI", response))

    for sender, msg in st.session_state.chat_history:
        st.write(f"**{sender}:** {msg}")