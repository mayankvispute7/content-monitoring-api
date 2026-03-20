# 🚀 Content Monitoring & Flagging System

A backend system built using **Django** and **Django REST Framework** that monitors external content, detects keyword matches, and enables a human review workflow with intelligent suppression logic.

---

## 📌 Project Overview

This project implements a simplified **Content Monitoring System** where:

- Users define keywords they want to track  
- The system scans content (mock dataset)  
- Matches content against keywords using a scoring algorithm  
- Generates flags for potential matches  
- Allows human reviewers to mark results as relevant or irrelevant  
- Prevents re-showing irrelevant content unless it is updated  

---

## ✨ Features

- ✅ Add and manage keywords  
- ✅ Scan content from mock dataset  
- ✅ Keyword-based matching with scoring  
- ✅ Flag generation system  
- ✅ Review workflow (pending / relevant / irrelevant)  
- ✅ **Suppression logic (core feature)**  
- ✅ Clean and modular backend architecture  

---

## 🛠 Tech Stack

- **Backend:** Python, Django  
- **API Framework:** Django REST Framework  
- **Database:** SQLite  
- **Version Control:** Git & GitHub  

---

## 🧠 Architecture

- **Models** → Define database structure  
- **Serializers** → Convert data to JSON  
- **Views** → Handle API requests  
- **Services** → Contain business logic (scoring, suppression)  

---

## ⚙️ Setup Instructions

```bash
git clone https://github.com/mayankvispute7/content-monitoring-api.git
cd content-monitoring-api
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

---

## 🔗 API Endpoints

| Method | Endpoint | Description |
|--------|--------|------------|
| POST | /keywords/ | Create a keyword |
| POST | /scan/ | Trigger content scan |
| GET | /flags/ | Retrieve all flags |
| PATCH | /flags/{id}/ | Update flag status |

---

## 📥 Sample API Usage

### Create Keyword
POST /keywords/
{
  "name": "django"
}

### Trigger Scan
POST /scan/

### Get Flags
GET /flags/

### Update Flag Status
PATCH /flags/1/
{
  "status": "irrelevant"
}

---

## 🧮 Matching Logic

| Condition | Score |
|----------|------|
| Exact keyword match in title | 100 |
| Partial keyword match in title | 70 |
| Keyword appears only in body | 40 |

---

## 🚨 Suppression Logic

If a flag is marked as **irrelevant**, it will not be shown again unless the content is updated.

Logic:
content.last_updated > flag.reviewed_at

---

## 📌 Assumptions

- Used mock dataset  
- Simple keyword matching  
- SQLite used for easy setup  

---

## 👨‍💻 Author

Mayank Vispute
