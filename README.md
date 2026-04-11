# 🛡️ AuditGuard AI
### Intelligent Fraud Detection for Employee Expenses

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=flat-square&logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?style=flat-square&logo=fastapi)
![Streamlit](https://img.shields.io/badge/Streamlit-Frontend-FF4B4B?style=flat-square&logo=streamlit)
![Docker](https://img.shields.io/badge/Docker-Containerized-2496ED?style=flat-square&logo=docker)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?style=flat-square&logo=sqlite)
![Status](https://img.shields.io/badge/Status-Prototype%20Complete-brightgreen?style=flat-square)

> **"To build an intelligent financial oversight system that transforms expense auditing from manual verification into automated fraud prevention."**

---

## 📌 Overview

**AuditGuard AI** is an intelligent expense auditing platform that automatically detects suspicious employee reimbursement claims using a rule-based fraud intelligence engine and a 0–100 risk scoring system.

The system analyzes expense behavior in real time, flags anomalies, and surfaces high-risk transactions through a centralized auditor dashboard — significantly reducing manual review overhead and improving financial oversight.

---

## 🚨 Problem Statement

Organizations lose millions annually due to fraudulent or policy-violating expense claims:

- 🔁 **Duplicate reimbursements** submitted across pay periods
- 📅 **Weekend / policy-violating claims** that bypass standard controls
- ✂️ **Split transactions** engineered to circumvent approval limits
- 💸 **Inflated travel or entertainment expenses**
- 🐌 **Slow, reactive manual auditing** that misses patterns

AuditGuard AI replaces reactive manual review with **proactive, automated fraud detection**.

---

## ✨ Features

### ✅ Core (Implemented)
| Feature | Description |
|---|---|
| Real-time Expense Submission | Employees submit claims via digital form |
| Fraud Detection Engine | Rule-based heuristic scoring on every claim |
| Risk Scoring (0–100) | Automated risk score assigned per submission |
| Employee Trust Scoring | Cumulative trust score based on claim history |
| High-Risk Audit Queue | Auditors see only flagged, prioritized claims |
| Employee Fraud Profiles | Per-employee fraud history and flag breakdown |
| Auto-Approval | Low-risk claims approved without manual review |
| Role-Based Dashboards | Separate Admin and Employee views |

### 🔭 Planned
- Machine learning–based fraud detection
- Behavioral anomaly tracking over time
- Configurable policy rule engine
- Cloud-native deployment (AWS / GCP)
- Advanced analytics and reporting

---

## 🏗️ Architecture

![AuditGuard AI Architecture](auditguard_architecture.svg)

### Application Flow
1. Employee submits an expense via the Streamlit frontend
2. FastAPI backend receives and validates the request
3. Fraud Engine applies heuristic rules and computes a risk score
4. Results and flags are persisted in SQLite
5. Admin dashboard renders high-risk claims in the audit queue
6. Admin approves or rejects flagged expenses

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Frontend | Streamlit |
| Backend | FastAPI |
| Database | SQLite |
| Fraud Engine | Custom Python (rule-based) |
| Visualization | Plotly |
| Containerization | Docker & Docker Compose |
| Version Control | Git & GitHub |
| Wireframes | Figma |
| Architecture Diagrams | Draw.io |

---

## 📂 Project Structure

```
software-project/
├── app/                    # FastAPI backend — routes & request handling
├── dashboard/              # Streamlit frontend — UI components & views
├── engine/                 # Fraud detection logic & risk scoring rules
├── data/                   # Dataset files for testing and seeding
├── Dockerfile.backend      # Docker image for FastAPI service
├── Dockerfile.frontend     # Docker image for Streamlit service
├── docker-compose.yml      # Service orchestration & networking
├── requirements.txt        # Python dependencies
├── auditguard.db           # SQLite database
└── README.md
```

---

## 🚀 Quick Start

### Prerequisites
- [Docker Desktop](https://www.docker.com/products/docker-desktop/) installed and running
- [Git](https://git-scm.com/) installed

### Run with Docker
```bash
# 1. Clone the repository
git clone <repository-url>
cd software-project

# 2. Build and start all services
docker compose up --build

# 3. Stop containers
docker compose down
```

### Access the App
| Service | URL |
|---|---|
| Frontend (Streamlit) | http://localhost:8501 |
| Backend API Docs (Swagger) | http://localhost:8000/docs |

---

## 🧠 Software Design

### Design Principles
AuditGuard AI is built following **Clean Architecture** and **SOLID** principles:

- **Modularity** — Independent service layers (Frontend, Backend, Fraud Engine) in separate containers allow isolated updates
- **High Cohesion** — Each component has one responsibility: `engine/` handles scoring logic; `app/` handles routing
- **Low Coupling** — The frontend communicates with the backend only through the API layer; the UI has no direct database access
- **Abstraction** — Pydantic models handle data validation, abstracting raw JSON into structured Python objects

### Key Design Decisions

**Separated Engine Logic** — The scoring engine is decoupled from API routes so logic can be tested independently of the web framework.

**Container-First Development** — Docker Compose manages internal networking so the frontend always resolves the backend service by DNS name, eliminating environment-specific bugs.

---

## 🌿 Branching Strategy

This project follows **GitHub Flow**:

- `main` — stable, production-ready code at all times
- Feature branches created for all new functionality
- Pull Requests required before merging into `main`
- Each branch linked to a GitHub Issue

```
main
├── feature-risk-legend
├── feature-auth-improvement
└── feature-dashboard-enhancement
```

---

## 👥 Target Users

| Persona | Needs |
|---|---|
| 🧑‍💼 Finance Auditors | Fast identification of high-risk claims without manual bulk review |
| 👨‍💻 Employees | Digital submission with transparent status and risk feedback |
| 🏢 Finance Managers / CFOs | Fraud analytics, reporting, and workforce trust scoring |

---

## 📊 Success Metrics

| Metric | Target |
|---|---|
| Policy violation detection rate | ≥ 90% |
| Reduction in manual audit volume | Significant decrease |
| Claim approval turnaround | Faster than manual baseline |
| Fraud visibility | Clear, centralized audit view |
| Deployment | Scalable & containerized |

---

## ⚠️ Assumptions & Constraints

**Assumptions**
- Organizations maintain digital expense records
- Initial fraud patterns are detectable via deterministic rules
- SQLite is sufficient for prototype-scale deployment

**Constraints**
- Rule-based engine only — no ML in current scope
- Local / Docker deployment (academic prototype)
- Basic authentication — no enterprise SSO

---

## 🧪 Development Tools

[VS Code](https://code.visualstudio.com/) · [Docker Desktop](https://www.docker.com/) · [GitHub Projects](https://github.com/features/issues) · [Figma](https://figma.com/) · [Draw.io](https://draw.io/)

---

## 📌 Project Status

**Prototype Complete** — The following are fully implemented and working:

- [x] Containerized backend (FastAPI) + frontend (Streamlit)
- [x] Fraud detection engine with heuristic rules
- [x] Risk scoring system (0–100)
- [x] Admin and Employee role-based dashboards
- [x] Docker Compose local deployment

---

<div align="center">
  <sub>Built with ❤️ · AuditGuard AI · Intelligent Financial Oversight</sub>
</div>
