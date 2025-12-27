# 🤖 SmartHire AI – AI-Powered Resume Screening System

SmartHire AI is an intelligent resume screening tool that helps companies automate candidate shortlisting. Using Machine Learning & NLP, it compares resume content with job requirements and instantly calculates a job match score.

---

## 🔍 Key Features

✔ Upload PDF Resume  
✔ Job Selection from Admin-Managed Database  
✔ AI Match Score (0–100%)  
✔ Color-Coded Performance Indicator  
✔ Django Frontend + Flask ML Backend  
✔ Automatic Resume Text Extraction  
✔ SQLite Database for Job Roles  
✔ Admin Panel to Manage Jobs  
✔ Clean and Professional UI Interface

---

## 🧠 Technology Stack

| Layer | Technology Used |
|------|----------------|
| Frontend | Django, HTML, CSS |
| Backend | Django + Flask API |
| AI Processing | Python NLP |
| Database | SQLite |
| Resume Parsing | PyPDF2 |
| Communication | REST API (Requests Module) |

---

## ⚙️ System Architecture

User → Django (Upload PDF) → API Request → Flask (NLP Processing)
← Match Score (0–100%) ← Result Page Visualization

## 📂 Project Folder Structure

SmartHireAI/
│
├── SmartHireAI/ # Django Project Config
├── SmartHireAIApp/ # Main Django App
│ ├── templates/ # HTML Templates
│ ├── static/css/ # Custom CSS
│ ├── views.py # Django Logic
│ ├── models.py # Job Model
│ ├── urls.py # URL Routing
│
├── app.py # Flask ML API
├── db.sqlite3 # Database
├── requirements.txt # Dependencies
└── README.md # Documentation

---

## 🚀 Installation & Setup

### 1️⃣ Clone the Project

git clone https://github.com/YOUR_USERNAME/SmartHire-AI.git
cd SmartHire-AI
2️⃣ Create Virtual Environment

python -m venv env
env\Scripts\activate     # Windows
3️⃣ Install Required Packages

pip install -r requirements.txt
4️⃣ Start Flask API

python app.py
5️⃣ Run Django Server

py manage.py runserver
Open in browser:

http://127.0.0.1:8000/
🧪 How to Use
1️⃣ Select a job position
2️⃣ Upload your resume (PDF)
3️⃣ Click Check Match
4️⃣ See AI-generated match score instantly 🎯

🔐 Admin Panel Access
Create Admin:


py manage.py createsuperuser
Login Panel:


http://127.0.0.1:8000/admin/
You can Add/Edit/Delete job roles here.

📸 UI Screenshots
(Add your images later)

Upload UI	Result UI
Image Here	Image Here

📈 Future Improvements
🔹 Support DOCX file format
🔹 Detailed skills match analytics
🔹 Candidate ranking for multiple resumes
🔹 Email / PDF report sharing
🔹 Cloud deployment (AWS / Render / Railway)

👩‍💻 Author
Sanika Jadhav
🔗 GitHub: https://github.com/Sanika-2511
