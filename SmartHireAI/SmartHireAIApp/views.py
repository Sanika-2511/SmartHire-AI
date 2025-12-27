from django.shortcuts import render
from .models import Job
import requests
import PyPDF2


def upload_resume(request):
    jobs = Job.objects.all()

    if request.method == "POST":
        resume_file = request.FILES.get("resume")
        job_id = request.POST.get("job")

        # Fetch selected job
        job = Job.objects.get(id=job_id)

        # -------- Extract text from PDF --------
        reader = PyPDF2.PdfReader(resume_file)
        resume_text = ""

        for page in reader.pages:
            text = page.extract_text()
            if text:
                resume_text += text

        # -------- Call Flask AI API --------
        response = requests.post(
            "http://127.0.0.1:5000/match",
            json={
                "resume": resume_text,
                "skills": [skill.strip() for skill in job.skills.split(",")]
            }
        )

        match_score = response.json().get("match_score", 0)

        # -------- Match Result Logic --------
        if match_score >= 70:
            status = "Good Match"
            css_class = "good"
        elif match_score >= 40:
            status = "Average Match"
            css_class = "average"
        else:
            status = "Poor Match"
            css_class = "poor"

        # -------- Render Result Page --------
        return render(request, "result.html", {
            "score": match_score,
            "job": job.title,
            "status": status,
            "css_class": css_class
        })

    # -------- GET Request --------
    return render(request, "upload.html", {"jobs": jobs})