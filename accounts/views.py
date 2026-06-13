import json
from urllib.parse import urlparse

from django.http import JsonResponse, HttpResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt

from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4

from .models import Session


def clean_website(url):
    if not url:
        return "Unknown"

    parsed = urlparse(url)
    domain = parsed.netloc

    if domain.startswith("www."):
        domain = domain[4:]

    return domain if domain else url


def is_valid_website(url):
    domain = clean_website(url)

    if domain in ["Unknown", ""]:
        return False

    if "127.0.0.1" in domain:
        return False

    if "localhost" in domain:
        return False

    return True


def is_suspicious_category(category):
    return category in [
        "Suspicious",
        "Copy Detected",
        "Paste Detected",
        "Frequent Tab Switching"
    ]


def calculate_suspicion_score(total, suspicious):
    if total == 0:
        return 0
    return min(int((suspicious / total) * 100), 100)


def get_warning_message(score):
    if score >= 70:
        return "High Risk Candidate Activity Detected"
    elif score >= 40:
        return "Warning: Suspicious Activity Found"
    return "Safe Interview Session"


@csrf_exempt
def start_session(request):
    if request.method == "POST":
        data = json.loads(request.body)

        website = data.get("website", "unknown")
        category = data.get("category", "Suspicious")

        if not is_valid_website(website):
            return JsonResponse({"message": "Ignored invalid website"})

        session = Session.objects.create(
            website=website,
            category=category,
            duration=data.get("duration", 0)
        )

        return JsonResponse({
            "message": "Activity saved successfully",
            "id": session.id
        })

    return JsonResponse({"message": "Only POST requests are allowed"})


def dashboard_data(request):
    sessions = Session.objects.all().order_by("-id")
    data = []

    for session in sessions[:10]:
        if not is_valid_website(session.website):
            continue

        data.append({
            "website": clean_website(session.website),
            "category": session.category,
            "duration": session.duration
        })

    return JsonResponse(data, safe=False)


def summary_data(request):
    valid_sessions = [
        session for session in Session.objects.all()
        if is_valid_website(session.website)
    ]

    total = len(valid_sessions)
    normal = len([s for s in valid_sessions if s.category == "Normal"])
    suspicious = len([s for s in valid_sessions if is_suspicious_category(s.category)])
    copy_alerts = len([s for s in valid_sessions if s.category == "Copy Detected"])
    paste_alerts = len([s for s in valid_sessions if s.category == "Paste Detected"])
    tab_switch_alerts = len([s for s in valid_sessions if s.category == "Frequent Tab Switching"])

    score = calculate_suspicion_score(total, suspicious)

    if score >= 70:
        risk = "High"
    elif score >= 40:
        risk = "Medium"
    else:
        risk = "Low"

    return JsonResponse({
        "total_activities": total,
        "normal_activities": normal,
        "suspicious_activities": suspicious,
        "copy_alerts": copy_alerts,
        "paste_alerts": paste_alerts,
        "tab_switch_alerts": tab_switch_alerts,
        "risk_level": risk,
        "suspicion_score": score,
        "warning": get_warning_message(score)
    })


def dashboard(request):
    valid_sessions = [
        session for session in Session.objects.all()
        if is_valid_website(session.website)
    ]

    total = len(valid_sessions)
    normal = len([s for s in valid_sessions if s.category == "Normal"])
    suspicious = len([s for s in valid_sessions if is_suspicious_category(s.category)])
    copy_alerts = len([s for s in valid_sessions if s.category == "Copy Detected"])
    paste_alerts = len([s for s in valid_sessions if s.category == "Paste Detected"])
    tab_switch_alerts = len([s for s in valid_sessions if s.category == "Frequent Tab Switching"])

    score = calculate_suspicion_score(total, suspicious)

    if score >= 70:
        risk = "High"
    elif score >= 40:
        risk = "Medium"
    else:
        risk = "Low"

    recent_sessions = Session.objects.all().order_by("-id")

    clean_sessions = []

    for session in recent_sessions:
        if not is_valid_website(session.website):
            continue

        clean_sessions.append({
            "website": clean_website(session.website),
            "category": session.category,
            "duration": session.duration
        })

        if len(clean_sessions) == 10:
            break

    context = {
        "total": total,
        "normal": normal,
        "suspicious": suspicious,
        "copy_alerts": copy_alerts,
        "paste_alerts": paste_alerts,
        "tab_switch_alerts": tab_switch_alerts,
        "risk": risk,
        "score": score,
        "warning": get_warning_message(score),
        "sessions": clean_sessions
    }

    return render(request, "dashboard.html", context)


def download_report(request):
    valid_sessions = [
        session for session in Session.objects.all()
        if is_valid_website(session.website)
    ]

    total = len(valid_sessions)
    normal = len([s for s in valid_sessions if s.category == "Normal"])
    suspicious = len([s for s in valid_sessions if is_suspicious_category(s.category)])
    copy_alerts = len([s for s in valid_sessions if s.category == "Copy Detected"])
    paste_alerts = len([s for s in valid_sessions if s.category == "Paste Detected"])
    tab_switch_alerts = len([s for s in valid_sessions if s.category == "Frequent Tab Switching"])

    score = calculate_suspicion_score(total, suspicious)

    if score >= 70:
        risk = "High"
    elif score >= 40:
        risk = "Medium"
    else:
        risk = "Low"

    response = HttpResponse(content_type="application/pdf")
    response["Content-Disposition"] = 'attachment; filename="InterviewTraceAI_Report.pdf"'

    pdf = canvas.Canvas(response, pagesize=A4)
    width, height = A4

    y = height - 50

    pdf.setFont("Helvetica-Bold", 20)
    pdf.drawString(170, y, "InterviewTraceAI Report")

    y -= 50
    pdf.setFont("Helvetica", 12)

    report_lines = [
        f"Total Activities: {total}",
        f"Normal Activities: {normal}",
        f"Suspicious Activities: {suspicious}",
        f"Copy Alerts: {copy_alerts}",
        f"Paste Alerts: {paste_alerts}",
        f"Tab Switch Alerts: {tab_switch_alerts}",
        f"Risk Level: {risk}",
        f"Suspicion Score: {score}%",
        f"Warning: {get_warning_message(score)}",
    ]

    for line in report_lines:
        pdf.drawString(60, y, line)
        y -= 25

    y -= 20
    pdf.setFont("Helvetica-Bold", 14)
    pdf.drawString(60, y, "Recent Activities")
    y -= 30

    pdf.setFont("Helvetica", 10)

    recent_sessions = Session.objects.all().order_by("-id")[:10]

    for session in recent_sessions:
        if not is_valid_website(session.website):
            continue

        line = f"{clean_website(session.website)} - {session.category}"
        pdf.drawString(60, y, line)
        y -= 20

        if y < 80:
            pdf.showPage()
            y = height - 50
            pdf.setFont("Helvetica", 10)

    pdf.save()
    return response