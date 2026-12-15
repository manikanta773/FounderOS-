from fastapi import FastAPI
from pydantic import BaseModel
import psycopg2
import google.generativeai as genai
class FounderQuestion(BaseModel):
    question: str
import os

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

app = FastAPI()
class Simulation(BaseModel):
    scenario_name: str
    revenue: float
    employees: int
    lost_customers: int

conn = psycopg2.connect(
    host="dpg-dcflogutlv9c73e0jj40-a.singapore-postgres.render.com",
    database="founderos_s758",
    user="postgresql",
    password="rqXjCkOsafV5MbLrzf8XSHfZpdjGqv1x",
    port="5432"
)

@app.get("/")
def home():
    return {
        "project": "FounderOS",
        "version": "1.0"
    }

@app.get("/dashboard")
def dashboard():

    cur = conn.cursor()

    cur.execute("SELECT COUNT(*) FROM leads")
    leads = cur.fetchone()[0]

    cur.execute("SELECT COUNT(*) FROM customers")
    customers = cur.fetchone()[0]

    cur.execute("SELECT SUM(monthly_revenue) FROM customers")
    revenue = cur.fetchone()[0]

    return {
        "total_leads": leads,
        "total_customers": customers,
        "total_revenue": float(revenue)
    }

@app.get("/startup-health")
def startup_health():

    cur = conn.cursor()

    cur.execute("SELECT COUNT(*) FROM customers")
    customers = cur.fetchone()[0]

    cur.execute("SELECT COUNT(*) FROM leads")
    leads = cur.fetchone()[0]

    cur.execute("SELECT COUNT(*) FROM outreach")
    outreach = cur.fetchone()[0]

    health_score = (
        customers * 20
        + leads * 5
        + outreach * 2
    )

    return {
        "health_score": health_score
    }
@app.get("/decisions")
def decisions():

    cur = conn.cursor()

    cur.execute("""
    SELECT
    decision_name,
    actual_result
    FROM decisions
    """)

    rows = cur.fetchall()

    return rows
@app.get("/top-customers")
def top_customers():

    cur = conn.cursor()

    cur.execute("""
    SELECT
    company_name,
    monthly_revenue
    FROM customers
    ORDER BY monthly_revenue DESC
    LIMIT 10
    """)

    rows = cur.fetchall()

    return rows
@app.get("/industry-analysis")
def industry_analysis():

    cur = conn.cursor()

    cur.execute("""
    SELECT
    industry,
    COUNT(*) AS leads
    FROM leads
    GROUP BY industry
    ORDER BY leads DESC
    """)

    rows = cur.fetchall()

    return rows
@app.get("/recommendation")
def recommendation():

    cur = conn.cursor()

    cur.execute("""
    SELECT
    industry,
    COUNT(*)
    FROM leads
    GROUP BY industry
    ORDER BY COUNT(*) DESC
    LIMIT 1
    """)

    top_industry = cur.fetchone()

    return {
        "recommendation":
        f"Focus on {top_industry[0]} industry. It has the highest number of leads."
    }
@app.get("/founder-summary")
def founder_summary():

    cur = conn.cursor()

    cur.execute("SELECT COUNT(*) FROM leads")
    leads = cur.fetchone()[0]

    cur.execute("SELECT COUNT(*) FROM customers")
    customers = cur.fetchone()[0]

    cur.execute("SELECT SUM(monthly_revenue) FROM customers")
    revenue = cur.fetchone()[0]

    return {
        "summary":
        f"FounderOS currently manages {leads} leads, {customers} customers and generates revenue of {revenue}."
    }
@app.get("/decision-score")
def decision_score():

    cur = conn.cursor()

    cur.execute("""
        SELECT COUNT(*)
        FROM decisions
    """)

    total_decisions = cur.fetchone()[0]

    return {
        "decision_score":
        total_decisions * 10
    }
@app.get("/founder-memory")
def founder_memory():

    cur = conn.cursor()

    cur.execute("""
        SELECT
        decision,
        lesson_learned
        FROM founder_memory
    """)

    rows = cur.fetchall()

    return rows
@app.get("/ceo-advisor")
def ceo_advisor():

    return {
        "advice":
        "Focus on SaaS customers and scale LinkedIn outreach campaigns."
    }
@app.get("/simulate-hiring")
def simulate_hiring():

    current_revenue = 10216
    employee_cost = 2000
    remaining_profit = current_revenue - employee_cost

    return {
        "current_revenue": current_revenue,
        "employee_cost": employee_cost,
        "remaining_profit": remaining_profit
    }
@app.get("/top-customers")
def top_customers():

    cur = conn.cursor()

    cur.execute("""
        SELECT
        company_name,
        monthly_revenue
        FROM customers
        ORDER BY monthly_revenue DESC
        LIMIT 10
    """)

    rows = cur.fetchall()

    return rows
@app.get("/risk-analysis")
def risk_analysis():

    cur = conn.cursor()

    cur.execute("SELECT COUNT(*) FROM customers")
    customers = cur.fetchone()[0]

    cur.execute("SELECT SUM(monthly_revenue) FROM customers")
    revenue = cur.fetchone()[0]

    if customers < 20:
        risk = "High"

    elif customers < 40:
        risk = "Medium"

    else:
        risk = "Low"

    return {
        "risk_level": risk,
        "customers": customers,
        "revenue": float(revenue)
    }
@app.get("/startup-score")
def startup_score():

    cur = conn.cursor()

    cur.execute("SELECT COUNT(*) FROM leads")
    leads = cur.fetchone()[0]

    cur.execute("SELECT COUNT(*) FROM customers")
    customers = cur.fetchone()[0]

    score = (
        leads * 2 +
        customers * 5
    )

    return {
        "score": score
    }
@app.get("/business-insight")
def business_insight():

    cur = conn.cursor()

    cur.execute("""
        SELECT industry,
        COUNT(*)
        FROM leads
        GROUP BY industry
        ORDER BY COUNT(*) DESC
        LIMIT 1
    """)

    top_industry = cur.fetchone()

    cur.execute("""
        SELECT company_name,
        monthly_revenue
        FROM customers
        ORDER BY monthly_revenue DESC
        LIMIT 1
    """)

    top_customer = cur.fetchone()

    return {
        "best_industry": top_industry[0],
        "top_customer": top_customer[0],
        "top_customer_revenue": float(top_customer[1])
    }
@app.get("/ai-insights")
def ai_insights():

    cur = conn.cursor()

    cur.execute("""
        SELECT COUNT(*) FROM leads
    """)
    leads = cur.fetchone()[0]

    cur.execute("""
        SELECT COUNT(*) FROM customers
    """)
    customers = cur.fetchone()[0]

    cur.execute("""
        SELECT SUM(monthly_revenue)
        FROM customers
    """)
    revenue = cur.fetchone()[0]

    cur.execute("""
        SELECT industry,
        COUNT(*)
        FROM leads
        GROUP BY industry
        ORDER BY COUNT(*) DESC
        LIMIT 1
    """)
    industry = cur.fetchone()[0]

    return {
        "leads": leads,
        "customers": customers,
        "revenue": float(revenue),
        "best_industry": industry
    }
    cur = conn.cursor()

    cur.execute("""
        SELECT
        company_name,
        monthly_revenue
        FROM customers
        ORDER BY monthly_revenue DESC
        LIMIT 1
    """)

    customer = cur.fetchone()

    return {
        "name": customer[0],
        "revenue": float(customer[1])
    }
@app.post("/save-simulation")
def save_simulation(sim: Simulation):

    cur = conn.cursor()

    cur.execute("""
        INSERT INTO simulations
        (
            scenario_name,
            revenue,
            employees,
            lost_customers
        )
        VALUES
        (%s,%s,%s,%s)
    """,
    (
        sim.scenario_name,
        sim.revenue,
        sim.employees,
        sim.lost_customers
    ))

    conn.commit()

    return {
        "message": "Simulation Saved"
    }
@app.get("/simulation-history")
def simulation_history():

    cur = conn.cursor()

    cur.execute("""
        SELECT
        simulation_id,
        scenario_name,
        revenue,
        employees,
        lost_customers,
        created_at
        FROM simulations
        ORDER BY simulation_id DESC
    """)

    rows = cur.fetchall()

    return rows
from pydantic import BaseModel

class User(BaseModel):
    username: str
    password: str

@app.post("/register")
def register(user: User):

    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO users
        (username, password)
        VALUES (%s, %s)
        """,
        (user.username, user.password)
    )

    conn.commit()

    return {
        "message": "User Registered"
    }
@app.post("/login")
def login(user: User):

    cur = conn.cursor()

    cur.execute(
        """
        SELECT *
        FROM users
        WHERE username=%s
        AND password=%s
        """,
        (user.username, user.password)
    )

    result = cur.fetchone()

    if result:

        return {"success": True}

    return {"success": False}
@app.get("/founder-ai")
def founder_ai():

    cur = conn.cursor()

    cur.execute("SELECT COUNT(*) FROM leads")
    leads = cur.fetchone()[0]

    cur.execute("SELECT COUNT(*) FROM customers")
    customers = cur.fetchone()[0]

    cur.execute(
        "SELECT SUM(monthly_revenue) FROM customers"
    )

    revenue = cur.fetchone()[0]

    prompt = f"""
    Startup Metrics

    Leads: {leads}
    Customers: {customers}
    Revenue: {revenue}

    You are an expert startup advisor.

    Give personalized business advice.
    """

    model = genai.GenerativeModel(
        "models/gemini-3.5-flash-lite"
    )

    response = model.generate_content(
        prompt
    )

    return {
        "advice": response.text
    }
@app.post("/ask-founder-ai")
def ask_founder_ai(data: FounderQuestion):

    model = genai.GenerativeModel(
        "models/gemini-3.5-flash-lite"
    )

    response = model.generate_content(
        data.question
    )

    return {
        "answer": response.text
    }