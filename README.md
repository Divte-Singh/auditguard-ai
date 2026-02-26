🛡️ AuditGuard AI — Intelligent Fraud Detection for Employee Expenses
📌 Project Overview

AuditGuard AI is an intelligent expense auditing platform designed to automatically detect suspicious employee reimbursement claims using rule-based fraud intelligence and risk scoring.

The system analyzes expense behavior in real time, assigns a fraud risk score (0–100), flags anomalies, and allows auditors to monitor high-risk transactions through a centralized dashboard.

By reducing manual audits and highlighting only risky claims, AuditGuard AI significantly improves financial oversight while saving organizational time and operational cost.

📌 Problem It Solves

Organizations lose millions annually due to:

Duplicate reimbursements

Weekend or policy-violating claims

Split transactions to bypass approval limits

Inflated travel or entertainment expenses

Manual auditing inefficiencies

Traditional auditing is reactive and slow.

AuditGuard AI introduces proactive fraud detection through automated risk analysis and centralized monitoring.

👥 Target Users (Personas)
🧑‍💼 Finance Auditors

Need a fast way to identify high-risk claims without reviewing thousands of transactions manually.

👨‍💻 Employees

Submit expenses digitally with transparent approval status and risk feedback.

🏢 Finance Managers / CFOs

Require fraud analytics, reporting, and workforce trust scoring insights.

🎯 Vision Statement

“To build an intelligent financial oversight system that transforms expense auditing from manual verification into automated fraud prevention.”

🚀 Key Features / Goals
✅ Core Features

Real-time expense submission

Automated fraud detection engine

Risk scoring system (0–100)

Employee trust scoring

High-risk audit queue

Employee fraud profiles

Auto-approval for low-risk claims

Role-based dashboards (Admin & Employee)

⭐ Future Enhancements

Machine learning fraud detection

Behavioral anomaly tracking

Policy rule engine

Cloud-native deployment

Advanced analytics dashboard

📊 Success Metrics

The system will be considered successful if it achieves:

≥ 90% detection of policy violations

Significant reduction in manual audits

Faster claim approval turnaround time

Clear fraud visibility for auditors

Scalable and containerized architecture

📌 Assumptions

Organizations maintain digital expense records

Employees submit truthful metadata

Fraud patterns can initially be detected via rules

SQLite is sufficient for prototype-scale deployment

⚠ Constraints

Rule-based engine (no ML yet)

Local/Docker deployment for academic scope

Basic authentication layer

Prototype-level infrastructure

🏗 System Architecture

AuditGuard AI follows a containerized service-based architecture:

Frontend (Streamlit)
        ↓
Backend API (FastAPI)
        ↓
Fraud Detection Engine
        ↓
SQLite Database
        ↓
Docker Container Environment
Components

Frontend: Streamlit dashboard

Backend: FastAPI REST API

Fraud Engine: Rule-based risk scoring logic

Database: SQLite

Containerization: Docker & Docker Compose

All services communicate through Docker’s internal network.

🧠 Application Flow

Employee submits expense.

Backend processes request.

Fraud engine applies rules.

Risk score and flags are generated.

Data stored in database.

Admin dashboard displays high-risk claims.

Admin approves/rejects flagged expenses.

🛠 Technology Stack
Layer	Technology
Frontend	Streamlit
Backend	FastAPI
Database	SQLite
Visualization	Plotly
Containerization	Docker
Version Control	Git & GitHub
Wireframes	Figma Free
Architecture Diagram	Draw.io
📂 Project Folder Structure
app/                    → FastAPI backend
dashboard/              → Streamlit frontend
engine/                 → Fraud detection logic
data/                   → Dataset files
Dockerfile.backend
Dockerfile.frontend
docker-compose.yml
requirements.txt
auditguard.db
README.md
🌿 Branching Strategy

This project follows GitHub Flow:

main branch contains stable production-ready code.

Feature branches are created for new functionality.

Pull Requests are used before merging.

Each feature is linked to a GitHub Issue.

Example branches:

feature-risk-legend
feature-auth-improvement
feature-dashboard-enhancement
🚀 Quick Start – Local Development
🔹 Prerequisites

Docker Desktop installed

Git installed

Python 3.10+ (optional for manual run)

🔹 Clone the Repository
git clone <your-repository-url>
cd software-project
🔹 Run Using Docker
docker compose up --build
🔹 Access the Application

Frontend (Streamlit):

http://localhost:8501

Backend API:

http://localhost:8000/docs
🔹 Stop Containers
docker compose down
🐳 Docker Setup

The system runs in two containers:

frontend → Streamlit (Port 8501)

backend → FastAPI (Port 8000)

Docker Compose manages:

Service communication

Internal networking

Port exposure

Environment configuration

📐 Architecture Diagram

The architecture diagram (Draw.io) includes:

Frontend → Backend → Fraud Engine → Database

Docker container environment

Deployment structure

Data flow arrows and legend


🎨 Figma Wireframes

Six UI screens were designed using Figma Free:

Login Screen

Dashboard

Submit Claim

My Claims

Audit Queue

Analytics


🧪 Development Tools

VS Code

Docker Desktop

GitHub Projects

Figma

Draw.io

📌 Project Status

Prototype completed with:

Containerized backend & frontend

Working fraud detection engine

Risk scoring system

Admin & Employee dashboards

Docker-based local deployment

📎 License

Academic Project – Software Engineering Course