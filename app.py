from flask import Flask, request, jsonify, render_template, g
from flask_cors import CORS
import mysql.connector
import pandas as pd
import re

app = Flask(__name__)
CORS(app)

# ---------------- DATABASE ----------------
def get_db():
    if 'db' not in g:
        g.db = mysql.connector.connect(
            host="localhost",
            user="root",
            password="YOUR_MYSQL_PASSWORD",
            database="scholarship_db"
        )
    return g.db

@app.teardown_appcontext
def close_db(error):
    db = g.pop('db', None)
    if db:
        db.close()

def get_scholarship_data():
    return [

         # ================= SCHOOL  =================
        {
            "name": "Pre-Matric Scholarship (NSP)",
            "provider": "Government of India – NSP",
            "education": "School",
            "stream": "Any",
            "degree": "NA",
            "min_score": 60,
            "years": [6,7,8,9,10],
            "description": "For students of Classes 6–10 from economically weaker sections.",
            "website": "https://scholarships.gov.in"
        },
        {
            "name": "NMMS Scholarship",
            "provider": "Ministry of Education",
            "education": "School",
            "stream": "Any",
            "degree": "NA",
            "min_score": 70,
            "years": [8,9,10],
            "description": "Merit-based scholarship to prevent dropouts after Class 8.",
            "website": "https://www.nmms.gov.in"
        },
        {
            "name": "Minority Pre-Matric Scholarship",
            "provider": "Ministry of Minority Affairs",
            "education": "School",
            "stream": "Any",
            "degree": "NA",
            "min_score": 55,
            "years": [6,7,8,9,10],
            "description": "For minority students studying in school.",
            "website": "https://www.minorityaffairs.gov.in"
        },
        {
            "name": "SC/ST Pre-Matric Scholarship",
            "provider": "Social Welfare Department",
            "education": "School",
            "stream": "Any",
            "degree": "NA",
            "min_score": 50,
            "years": [6,7,8,9,10],
            "description": "For SC/ST students to support school education.",
            "website": "https://scholarships.gov.in"
        },
        {
            "name": "Army Welfare Education Scholarship",
            "provider": "Indian Army Welfare Organisation",
            "education": "School",
            "stream": "Any",
            "degree": "NA",
            "min_score": 55,
            "years": [6,7,8,9,10,11,12],
            "description": "For children of serving and retired Army personnel.",
            "website": "https://www.indianarmy.nic.in"
        },
        {
            "name": "NTSE Scholarship",
            "provider": "NCERT",
            "education": "School",
            "stream": "Any",
            "degree": "NA",
            "min_score": 75,
            "years": [10],
            "description": "National-level merit scholarship for Class 10 students.",
            "website": "https://ncert.nic.in"
        },

        # ================= INTERMEDIATE  =================
        {
            "name": "Central Sector Scholarship (NSP)",
            "provider": "Government of India – NSP",
            "education": "Intermediate",
            "stream": "Any",
            "degree": "NA",
            "min_score": 75,
            "years": [11,12],
            "description": "For students in Class 11–12 securing top percentile marks.",
            "website": "https://scholarships.gov.in"
        },
        {
            "name": "INSPIRE Scholarship (Inter)",
            "provider": "DST, Govt of India",
            "education": "Intermediate",
            "stream": "MPC/BiPC",
            "degree": "NA",
            "min_score": 80,
            "years": [11,12],
            "description": "For science stream students pursuing MPC or BiPC.",
            "website": "https://online-inspire.gov.in"
        },
        {
            "name": "Minority Post-Matric Scholarship",
            "provider": "Ministry of Minority Affairs",
            "education": "Intermediate",
            "stream": "Any",
            "degree": "NA",
            "min_score": 65,
            "years": [11,12],
            "description": "For minority students in Intermediate education.",
            "website": "https://scholarships.gov.in"
        },
        {
            "name": "SC/ST Post-Matric Scholarship (Inter)",
            "provider": "Social Welfare Department",
            "education": "Intermediate",
            "stream": "Any",
            "degree": "NA",
            "min_score": 60,
            "years": [11,12],
            "description": "For SC/ST students pursuing Intermediate education.",
            "website": "https://scholarships.gov.in"
        },
        {
            "name": "State Board Merit Scholarship",
            "provider": "State Government",
            "education": "Intermediate",
            "stream": "Any",
            "degree": "NA",
            "min_score": 70,
            "years": [11,12],
            "description": "State-level merit-based scholarship for Inter students.",
            "website": "https://scholarships.gov.in"
        },

        # ================= UG  =================
        {
            "name": "AICTE Pragati Scholarship",
            "provider": "AICTE",
            "education": "UG",
            "stream": "Engineering",
            "degree": "B.Tech",
            "min_score": 7.5,
            "years": [1,2,3,4],
            "description": "For girl students pursuing B.Tech/B.E.",
            "website": "https://www.aicte-india.org"
        },
        {
            "name": "AICTE Saksham Scholarship",
            "provider": "AICTE",
            "education": "UG",
            "stream": "Engineering",
            "degree": "B.Tech",
            "min_score": 7.0,
            "years": [1,2,3,4],
            "description": "For differently-abled students in technical education.",
            "website": "https://www.aicte-india.org"
        },
        {
            "name": "INSPIRE Scholarship (UG)",
            "provider": "DST",
            "education": "UG",
            "stream": "Science",
            "degree": "B.Sc",
            "min_score": 8.0,
            "years": [1,2,3],
            "description": "For students pursuing basic science degrees.",
            "website": "https://online-inspire.gov.in"
        },
        {
            "name": "NSP Merit-cum-Means Scholarship",
            "provider": "Minority Affairs",
            "education": "UG",
            "stream": "Any",
            "degree": "Any",
            "min_score": 6.5,
            "years": [1,2,3,4],
            "description": "For minority students in professional courses.",
            "website": "https://scholarships.gov.in"
        },
        {
            "name": "Prime Minister Scholarship Scheme (PMSS)",
            "provider": "Ministry of Defence",
            "education": "UG",
            "stream": "Any",
            "degree": "Any",
            "min_score": 6.0,
            "years": [1,2,3,4],
            "description": "For wards of Ex-Servicemen and CAPF personnel.",
            "website": "https://ksb.gov.in"
        },
        {
            "name": "Tata Trusts Scholarship",
            "provider": "Tata Trusts",
            "education": "UG",
            "stream": "Any",
            "degree": "Any",
            "min_score": 7.0,
            "years": [1,2,3,4],
            "description": "For meritorious students from low-income families.",
            "website": "https://www.tatatrusts.org"
        },
        {
            "name": "Reliance Foundation Scholarship",
            "provider": "Reliance Foundation",
            "education": "UG",
            "stream": "Engineering",
            "degree": "B.Tech",
            "min_score": 7.5,
            "years": [1,2],
            "description": "For engineering students with strong academic records.",
            "website": "https://www.reliancefoundation.org"
        },

        # ================= PG =================
        {
            "name": "UGC PG Scholarship",
            "provider": "UGC",
            "education": "PG",
            "stream": "Any",
            "degree": "Any",
            "min_score": 7.0,
            "years": [1,2],
            "description": "For postgraduate students in recognized universities.",
            "website": "https://www.ugc.gov.in"
        },
        {
            "name": "Indira Gandhi PG Scholarship",
            "provider": "UGC",
            "education": "PG",
            "stream": "Any",
            "degree": "Any",
            "min_score": 7.5,
            "years": [1,2],
            "description": "For single girl child pursuing PG education.",
            "website": "https://www.ugc.gov.in"
        },
        {
            "name": "Rajiv Gandhi National Fellowship",
            "provider": "UGC",
            "education": "PG",
            "stream": "Any",
            "degree": "Any",
            "min_score": 8.0,
            "years": [1,2],
            "description": "For SC/ST students pursuing PG and research.",
            "website": "https://www.ugc.gov.in"
        },
        {
            "name": "Maulana Azad National Fellowship",
            "provider": "Minority Affairs",
            "education": "PG",
            "stream": "Any",
            "degree": "Any",
            "min_score": 7.5,
            "years": [1,2],
            "description": "For minority students pursuing higher education.",
            "website": "https://www.minorityaffairs.gov.in"
        },
        {
            "name": "Aditya Birla Scholarship",
            "provider": "Aditya Birla Group",
            "education": "PG",
            "stream": "Any",
            "degree": "MBA",
            "min_score": 8.0,
            "years": [1,2],
            "description": "Leadership-based scholarship for MBA students.",
            "website": "https://www.adityabirlascholars.net"
        },
        {
            "name": "State PG Merit Scholarship",
            "provider": "State Government",
            "education": "PG",
            "stream": "Any",
            "degree": "Any",
            "min_score": 6.5,
            "years": [1,2],
            "description": "Merit-based PG scholarship at state level.",
            "website": "https://scholarships.gov.in"
        }
    ]

# ---------------- FILTER LOGIC ----------------
def filter_scholarships(profile):
    df = pd.DataFrame(get_scholarship_data())

    edu = profile["education"]
    year = int(profile["year"])
    score = float(profile["score"])

    df = df[df["education"] == edu]
    df = df[df["years"].apply(lambda y: year in y)]
    df = df[df["min_score"] <= score]

    if profile["stream"] != "Any":
        df = df[(df["stream"] == profile["stream"]) | (df["stream"] == "Any")]

    if profile["degree"] not in ["Any","NA"]:
        df = df[(df["degree"] == profile["degree"]) | (df["degree"] == "Any")]

    return df.to_dict(orient="records")

# ---------------- ROUTES ----------------
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/all-scholarships")
def all_scholarships():
    return jsonify(success=True, scholarships=get_scholarship_data())

@app.route("/api/register", methods=["POST"])
def register():
    data = request.json
    pattern = r'^(?=.*[A-Za-z])(?=.*\d)(?=.*[@$!%*#?&])[A-Za-z\d@$!%*#?&]{6,12}$'

    if not re.match(pattern, data["username"]) or not re.match(pattern, data["password"]):
        return jsonify(success=False, message="Invalid credentials"), 400

    db = get_db()
    cur = db.cursor()
    try:
        cur.execute(
            "INSERT INTO users(username,password) VALUES(%s,%s)",
            (data["username"], data["password"])
        )
        db.commit()
        return jsonify(success=True)
    except:
        return jsonify(success=False), 409

@app.route("/api/login", methods=["POST"])
def login():
    data = request.json
    db = get_db()
    cur = db.cursor(dictionary=True)
    cur.execute(
        "SELECT * FROM users WHERE username=%s AND password=%s",
        (data["username"], data["password"])
    )
    return jsonify(success=bool(cur.fetchone()))

@app.route("/api/filter", methods=["POST"])
def filter_api():
    return jsonify(success=True, scholarships=filter_scholarships(request.json))

# ---------------- RUN ----------------
if __name__ == "__main__":
    app.run(debug=True)
