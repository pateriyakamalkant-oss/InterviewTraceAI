InterviewTraceAI

Overview

InterviewTraceAI is a browser activity monitoring and interview proctoring system developed using Django and a Chrome Extension. It tracks user activities during online interviews and generates a risk analysis report based on suspicious behavior.

---

Features

- Website Activity Tracking
- Copy Detection
- Paste Detection
- Frequent Tab Switching Detection
- Suspicion Score Calculation
- Risk Level Classification
- Interactive Dashboard
- Pie Chart Visualization
- Activity Trend Graph
- Recent Websites Table
- PDF Report Generation

---

Tech Stack

Backend

- Python
- Django
- SQLite

Frontend

- HTML
- CSS
- JavaScript

Browser Extension

- Chrome Extension (Manifest V3)

Libraries

- ReportLab

---

Working

1. Chrome Extension monitors browser activities.
2. Activity data is sent to Django backend.
3. Data is stored in SQLite database.
4. Dashboard displays normal and suspicious activities.
5. Risk level and suspicion score are calculated.
6. PDF report can be downloaded for interview analysis.

---

Suspicious Activities Tracked

- Suspicious Website Visits
- Copy Operations
- Paste Operations
- Frequent Tab Switching

---

Dashboard Features

- Total Activities
- Normal Activities
- Suspicious Activities
- Copy Alerts
- Paste Alerts
- Tab Switch Alerts
- Risk Level
- Suspicion Score
- Interview Warning
- Pie Chart
- Activity Trend Graph
- Recent Websites Table
- Download PDF Report

---

Project Structure

InterviewTraceAI
│
├── accounts
├── extension
├── interviewtrace
├── templates
├── db.sqlite3
├── manage.py
└── README.md

---

Future Enhancements

- AI-Based Cheating Detection
- Face Detection
- Eye Tracking
- Voice Monitoring
- Real-Time Alerts

---

Author

Kamalkant Pateriya

---

License

MIT License