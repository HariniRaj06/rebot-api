# **Robot Management API** 🤖  

A **FastAPI-based backend system** for managing autonomous robots and their activity logs. This API allows you to **register robots, update their status, track vision results, and store logs** with a clean SQLite database.  

Designed for robotics projects, automated inspections, and real-time monitoring dashboards.  

---

## **Features**

- **Robot Registration** – Create robots with unique ID, name, type, and status  
- **Status Update** – Update battery %, location, mode (idle, charging, active), or error state  
- **Robot Retrieval** – List all robots or retrieve individual robot details  
- **Activity Logs** – Record and retrieve robot actions or error logs  
- **Error Handling** – Proper HTTP status codes and JSON error messages  
- **Database Support** – Lightweight SQLite for quick development  
- **Interactive API Docs** – Swagger UI for testing endpoints  

---

## **Folder Structure** 

robot-api/
├─ .venv/ # Virtual environment
├─ main.py # API entry point
├─ database.py # Database connection
├─ models.py # SQLAlchemy models
├─ schemas.py # Pydantic request/response models
├─ routers/
│ ├─ init.py
│ ├─ robots.py # Robot endpoints
│ └─ logs.py # Log endpoints
├─ requirements.txt
├─ README.md


---

## **Installation & Setup**   

1. **Clone the repository**  

```bash
git clone <your-repo-link>
cd robot-api

Create a virtual environment

python -m venv .venv
& .venv\Scripts\Activate.ps1  # Windows PowerShell



install dependencies

pip install -r requirements.txt


Run the API

python -m uvicorn main:app --reload


Access API documentation

Open browser → http://127.0.0.1:8000/docs for interactive Swagger UI.




