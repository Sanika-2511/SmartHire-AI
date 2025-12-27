from flask import Flask, request, jsonify
import re

app = Flask(__name__)

@app.route("/match", methods=["POST"])
def match_resume():
    resume_text = request.json.get("resume", "")
    job_skills = request.json.get("skills", [])

    resume_text = resume_text.lower()

    matched = 0
    for skill in job_skills:
        if re.search(skill.lower(), resume_text):
            matched += 1

    score = int((matched / len(job_skills)) * 100) if job_skills else 0

    return jsonify({
        "match_score": score
    })

if __name__ == "__main__":
    app.run(port=5000, debug=True)
