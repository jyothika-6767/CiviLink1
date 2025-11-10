# backend/app.py
from flask import Flask, request, jsonify
from flask_cors import CORS
from ai_service import classify_image
from email.message import EmailMessage
import smtplib, sqlite3, os, datetime

app = Flask(__name__)
CORS(app)

DEPARTMENT_EMAILS = {
    "road": "roads.department@civic.gov",
    "garbage": "sanitation@civic.gov",
    "streetlight": "electricity@civic.gov",
    "water": "waterworks@civic.gov",
    "other": "support@civic.gov"
}

# Initialize DB
def init_db():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS issues
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  issue_type TEXT, address TEXT, landmark TEXT,
                  description TEXT, department TEXT, status TEXT,
                  submitted_at TEXT)''')
    conn.commit()
    conn.close()

@app.route('/report', methods=['POST'])
def report_issue():
    file = request.files['image']
    description = request.form['description']
    address = request.form['address']
    landmark = request.form['landmark']

    issue_type = classify_image(file)
    department_email = DEPARTMENT_EMAILS.get(issue_type, DEPARTMENT_EMAILS['other'])
    send_email(department_email, issue_type, description, address, landmark)

    # Save to DB
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute("INSERT INTO issues (issue_type, address, landmark, description, department, status, submitted_at) VALUES (?, ?, ?, ?, ?, ?, ?)",
              (issue_type, address, landmark, description, department_email, "Pending", datetime.datetime.now().isoformat()))
    conn.commit()
    conn.close()

    return jsonify({
        "status": "success",
        "issue_type": issue_type,
        "department": department_email,
        "message": "Issue submitted successfully."
    })

def send_email(to, issue_type, description, address, landmark):
    msg = EmailMessage()
    msg["Subject"] = f"[CiviLink] New {issue_type.title()} Issue Reported"
    msg["From"] = "civilink.alerts@gmail.com"   # use your Gmail
    msg["To"] = to
    msg.set_content(f"""
A new issue has been reported by a citizen.

Type: {issue_type.title()}
Description: {description}
Address: {address}
Landmark: {landmark}
    """)

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login("civilink.alerts@gmail.com", "YOUR_APP_PASSWORD")
        server.send_message(msg)

@app.route('/issues', methods=['GET'])
def list_issues():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute("SELECT * FROM issues")
    data = [dict(id=row[0], issue_type=row[1], address=row[2], landmark=row[3],
                 description=row[4], department=row[5], status=row[6],
                 submitted_at=row[7]) for row in c.fetchall()]
    conn.close()
    return jsonify(data)

if __name__ == '__main__':
    init_db()
    app.run(debug=True)

