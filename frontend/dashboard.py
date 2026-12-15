
import streamlit as st
import requests
import pandas as pd

st.set_page_config(
    page_title="FounderOS",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>

.block-container{
    padding-top:1rem;
}

[data-testid="stSidebar"]{
    background:#F8FAFC;
}

.stMetric{
    background:white;
    border:1px solid #E5E7EB;
    padding:15px;
    border-radius:12px;
}

div[data-testid="metric-container"]{
    background:white;
    padding:10px;
    border-radius:12px;
    border:1px solid #E5E7EB;
}

</style>
""",
unsafe_allow_html=True)
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:

    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:

        st.markdown("""
        <div style="
        background-color:#E8F5E9;
        padding:25px;
        border-radius:15px;
        text-align:center;
        border:1px solid #C8E6C9;
        ">

        <h1>🚀 FounderOS</h1>

        <h3>AI Startup Intelligence Platform</h3>

        <p>
        Build • Analyze • Scale
        </p>

        </div>
        """,
        unsafe_allow_html=True)

        st.write("")

        username = st.text_input(
            "👤 Username"
        )

        password = st.text_input(
            "🔒 Password",
            type="password"
        )

        if st.button("🚀 Login", use_container_width=True):

            login_data = {
                "username": username,
                "password": password
            }

            response = requests.post(
    "https://founderos-backend-fnwr.onrender.com/login",
    json=login_data
).json()

            if response["success"]:

                st.session_state.logged_in = True
                st.rerun()

            else:

                st.error(
                    "Invalid Username or Password"
                )

        st.divider()

        with st.expander("📝 Create New Account"):

            new_user = st.text_input(
                "New Username"
            )

            new_pass = st.text_input(
                "New Password",
                type="password"
            )

            if st.button(
                "Create Account",
                use_container_width=True
            ):

                response = requests.post(
                    "https://founderos-backend-fnwr.onrender.com/register",
                    json={
                        "username": new_user,
                        "password": new_pass
                    }
                )

                if response.status_code == 200:

                    st.success(
                        "✅ Account Created Successfully"
                    )

                else:

                    st.error(
                        "Registration Failed"
                    )

    st.stop()
# ==================================
# SIDEBAR
# ==================================

st.sidebar.title("🚀 FounderOS")

st.sidebar.caption(
    "AI Startup Intelligence Platform"
)

st.sidebar.markdown("---")

st.sidebar.success(
    "✅ FounderOS Ready"
)

st.sidebar.info(
    """
    Revenue Tracking

    Customer Growth

    AI Business Advisor

    Decision Intelligence
    """
)

st.sidebar.markdown("---")

page = st.sidebar.selectbox(
    "Navigation",
    [
        "🏠 Home",
        "📊 Dashboard",
        "✈️ Flight Simulator",
        "🤖 AI Founder Advisor",
        "🧠 Founder Memory",
        "👑 CEO Advisor",
        "📈 Top Customers",
        "🤖 Ask FounderOS",
        "⚠️ Risk Analysis",
        "🏆 Startup Score",
        "⚔️ Scenario Comparison",
        "📜 Simulation History"
    ]
)

st.sidebar.markdown("---")

st.sidebar.info(
    """
    FounderOS v1.0

    AI-Powered Startup
    Decision Intelligence Platform
    """
)
# ==================================
# HOME PAGE
# ==================================
if page == "🏠 Home":

    st.markdown("""
    <div style="
    background: linear-gradient(90deg,#E3F2FD,#F3E5F5);
    padding:25px;
    border-radius:15px;
    ">

    <h1>🚀 FounderOS</h1>

    <h4>Your AI Startup Intelligence Platform</h4>

    <p>
    Track growth, analyze risks, simulate startup decisions and get AI-powered advice.
    </p>

    </div>
    """, unsafe_allow_html=True)

    st.write("")

    st.info(
        """
        Welcome back Founder.

        Monitor growth, analyze opportunities,
        simulate startup decisions and use AI
        to scale your startup faster.
        """
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "💰 Revenue",
        "₹10,216",
        "+12%"
    )

    col2.metric(
        "👥 Customers",
        "34",
        "+4"
    )

    col3.metric(
        "⚠️ Risk",
        "LOW"
    )

    col4.metric(
        "🏆 Startup Score",
        "250",
        "+15"
    )

    st.divider()

    st.subheader("💡 FounderOS Insights")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.success(
            "📈 Revenue growth is healthy"
        )

    with col2:
        st.info(
            "👥 Customer acquisition is stable"
        )

    with col3:
        st.warning(
            "🚀 Focus on scaling customers"
        )

    st.markdown("---")

    st.subheader("🚀 Quick Actions")

    col1, col2, col3 = st.columns(3)

    with col1:
        if st.button("🤖 Ask AI"):
            pass

    with col2:
        if st.button("✈️ Run Simulation"):
            pass

    with col3:
        if st.button("📈 View Dashboard"):
            pass

# ==================================
# DASHBOARD
# ==================================
elif page == "📊 Dashboard":

    st.title("🚀 FounderOS Dashboard")

    dashboard = requests.get(
        "https://founderos-backend-fnwr.onrender.com/dashboard"
    ).json()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Total Leads",
            dashboard["total_leads"]
        )

    with col2:
        st.metric(
            "Total Customers",
            dashboard["total_customers"]
        )

    with col3:
        st.metric(
            "Total Revenue",
            dashboard["total_revenue"]
        )

    st.divider()

    st.subheader("📈 Revenue Trend")

    chart_data = pd.DataFrame({
        "Month": [
            "Jan",
            "Feb",
            "Mar",
            "Apr",
            "May"
        ],
        "Revenue": [
            2000,
            4000,
            6000,
            8000,
            dashboard["total_revenue"]
        ]
    })

    st.line_chart(
        chart_data.set_index("Month")
    )

    st.divider()

    st.subheader(
        "📊 Leads vs Customers"
    )

    funnel_data = pd.DataFrame({
        "Category": [
            "Leads",
            "Customers"
        ],
        "Count": [
            dashboard["total_leads"],
            dashboard["total_customers"]
        ]
    })

    st.bar_chart(
        funnel_data.set_index(
            "Category"
        )
    )
# ==================================
# FLIGHT SIMULATOR
# ==================================

elif page == "✈️ Flight Simulator":

    st.title("✈️ Startup Flight Simulator")

    current_revenue = st.number_input(
        "Current Revenue",
        value=10000
    )

    increase = st.slider(
        "Price Increase %",
        0,
        100,
        20
    )

    predicted_revenue = current_revenue * (1 + increase / 100)

    st.session_state["predicted_revenue"] = predicted_revenue

    st.metric(
        "Predicted Revenue",
        predicted_revenue
    )

    employees = st.number_input(
        "New Employees",
        value=1
    )

    st.session_state["employees"] = employees

    employee_cost = employees * 2000

    st.metric(
        "Additional Monthly Cost",
        employee_cost
    )

    lost_customers = st.number_input(
        "Customers Lost",
        value=5
    )

    st.session_state["lost_customers"] = lost_customers

    revenue_loss = lost_customers * 299

    st.metric(
        "Estimated Revenue Loss",
        revenue_loss
    )

    scenario_name = st.text_input(
        "Scenario Name"
    )

    if st.button("Save Scenario"):

        payload = {
            "scenario_name": scenario_name,
            "revenue": predicted_revenue,
            "employees": employees,
            "lost_customers": lost_customers
        }

        response = requests.post(
            "https://founderos-backend-fnwr.onrender.com/save-simulation",
            json=payload
        )

        if response.status_code == 200:
            st.success("Scenario Saved Successfully")
        else:
            st.error("Failed to Save Scenario")
# ==================================
# FOUNDER MEMORY
# ==================================

elif page == "🧠 Founder Memory":

    st.title("🧠 Founder Memory")

    memory = requests.get(
        "https://founderos-backend-fnwr.onrender.com/founder-memory"
        
    ).json()

    df = pd.DataFrame(
        memory,
        columns=["Decision", "Lesson"]
    )

    st.dataframe(
        df,
        use_container_width=True
    )

# ==================================
# CEO ADVISOR
# ==================================

elif page == "👑 CEO Advisor":

    st.title("👑 CEO Advisor")

    revenue = st.session_state.get(
        "predicted_revenue",
        10000
    )

    employees = st.session_state.get(
        "employees",
        1
    )

    lost_customers = st.session_state.get(
        "lost_customers",
        0
    )

    if revenue > 20000 and lost_customers < 10:

        st.success(
            "Recommendation: Scale aggressively. Revenue is strong and customer churn is low."
        )

    elif revenue > 10000:

        st.info(
            "Recommendation: Continue acquiring customers before expanding heavily."
        )

    else:

        st.warning(
            "Recommendation: Focus on revenue growth before increasing costs."
        )

    st.write(
        f"Revenue: ₹{revenue}"
    )

    st.write(
        f"Employees: {employees}"
    )

    st.write(
        f"Customers Lost: {lost_customers}"
    )

# ==================================
# TOP CUSTOMERS
# ==================================

elif page == "📈 Top Customers":

    st.title("📈 Top Customers")

    customers = requests.get(
        "https://founderos-backend-fnwr.onrender.com/top-customers"
    ).json()

    df = pd.DataFrame(
        customers,
        columns=["Customer", "Revenue"]
    )

    st.dataframe(
        df,
        use_container_width=True
    )

    st.divider()

    st.subheader(
        "📈 Revenue Distribution"
    )

    chart_df = df.set_index(
        "Customer"
    )

    st.bar_chart(
        chart_df
    )

# ==================================
# ASK FOUNDEROS
# ==================================
# 
elif page == "🤖 Ask FounderOS":

    st.title("🤖 Ask FounderOS")

    question = st.text_input(
        "Ask a business question"
    )

    if question:

        try:

            data = requests.get(
    "https://founderos-backend-fnwr.onrender.com/ai-insights"
).json()

            insight = requests.get(
    "https://founderos-backend-fnwr.onrender.com/business-insight"
).json()

            q = question.lower()

            if "industry" in q:

                st.success(
                    f"Best industry: {insight['best_industry']}"
                )

            elif "customer" in q:

                st.success(
                    f"Top customer: {insight['top_customer']}"
                )

            elif "lead" in q:

                st.success(
                    f"Current leads: {data['leads']}"
                )

            elif "revenue" in q:

                st.success(
                    f"Current revenue: ₹{data['revenue']}"
                )

            elif "risk" in q:

                st.warning(
                    "Current risk level: Medium"
                )

            elif "hire" in q:

                st.info(
                    "Hire only if revenue growth remains consistent."
                )

            else:

                st.info(
                    "FounderOS does not have enough information yet."
                )

        except Exception as e:

            st.error(
                f"Error: {e}"
            )

# ==================================
# RISK ANALYSIS
# ==================================

elif page == "⚠️ Risk Analysis":

    st.title("⚠️ Risk Analysis")

    revenue = st.session_state.get(
        "predicted_revenue",
        10000
    )

    st.metric(
        "Simulated Revenue",
        revenue
    )

    if revenue < 5000:

        st.error(
            "Risk Level: HIGH"
        )

    elif revenue < 15000:

        st.warning(
            "Risk Level: MEDIUM"
        )

    else:

        st.success(
            "Risk Level: LOW"
        )

# ==================================
# STARTUP SCORE
# ==================================

elif page == "🏆 Startup Score":

    st.title("🏆 Startup Score")

    revenue = st.session_state.get(
        "predicted_revenue",
        10000
    )

    employees = st.session_state.get(
        "employees",
        1
    )

    lost_customers = st.session_state.get(
        "lost_customers",
        0
    )

    score = 0

    score += revenue / 100

    if employees < 10:
        score += 50

    if lost_customers < 10:
        score += 50

    score = int(score)

    st.metric(
        "FounderOS Score",
        score
    )

    st.write(
        f"Revenue Contribution: {int(revenue/100)}"
    )

    st.write(
        f"Employee Bonus: {'+50' if employees < 10 else '0'}"
    )

    st.write(
        f"Customer Retention Bonus: {'+50' if lost_customers < 10 else '0'}"
    )
elif page == "⚔️ Scenario Comparison":

    st.title("⚔️ Scenario Comparison")

    st.subheader("Scenario A")

    revenue_a = st.number_input(
        "Revenue A",
        value=50000
    )

    employees_a = st.number_input(
        "Employees A",
        value=5
    )

    customers_lost_a = st.number_input(
        "Lost Customers A",
        value=5
    )

    score_a = (
        revenue_a
        - employees_a * 2000
        - customers_lost_a * 299
    )

    st.metric(
        "Scenario A Score",
        int(score_a)
    )

    st.divider()

    st.subheader("Scenario B")

    revenue_b = st.number_input(
        "Revenue B",
        value=65000
    )

    employees_b = st.number_input(
        "Employees B",
        value=8
    )

    customers_lost_b = st.number_input(
        "Lost Customers B",
        value=4
    )

    score_b = (
        revenue_b
        - employees_b * 2000
        - customers_lost_b * 299
    )

    st.metric(
        "Scenario B Score",
        int(score_b)
    )

    st.divider()

    if score_a > score_b:

        st.success(
            "🏆 Scenario A Wins"
        )

    elif score_b > score_a:

        st.success(
            "🏆 Scenario B Wins"
        )

    else:

        st.info(
            "Both scenarios are equal."
        )
elif page == "📜 Simulation History":

    st.title("📜 Simulation History")

    history = requests.get(
    "https://founderos-backend-fnwr.onrender.com/simulation-history"
).json()

    df = pd.DataFrame(
        history,
        columns=[
            "ID",
            "Scenario",
            "Revenue",
            "Employees",
            "Lost Customers",
            "Created At"
        ]
    )

    st.dataframe(
        df,
        use_container_width=True
    )

    st.divider()

    st.subheader(
        "📊 Revenue by Scenario"
    )

    if not df.empty:

        chart_df = df.set_index(
            "Scenario"
        )[["Revenue"]]

        st.bar_chart(
            chart_df
        )
elif page == "🤖 AI Founder Advisor":

    st.title("🤖 AI Founder Advisor")

    if "messages" not in st.session_state:
        st.session_state.messages = []

    question = st.text_area(
        "Ask FounderOS AI",
        placeholder="Ask anything about business, startups, marketing, sales, coding, deployment or growth..."
    )

    if st.button("Ask AI"):

        with st.spinner("FounderOS is thinking..."):

            response = requests.post(
                "https://founderos-backend-fnwr.onrender.com/ask-founder-ai",
                json={
                    "question": question
                }
            ).json()

            st.session_state.messages.append(
                {
                    "role": "user",
                    "content": question
                }
            )

            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": response["answer"]
                }
            )

    for msg in st.session_state.messages:

        st.chat_message(
            msg["role"]
        ).write(
            msg["content"]
        )