# Merge Conflict Resolution Assistant

**Student Name:** Mahin Katariya  
**Project Type:** Git Automation & Containerization  
**Difficulty:** Intermediate  

---

## Project Overview

### Problem Statement
Developers often struggle to identify and count merge conflicts in large codebases. Manually searching for `<<<<<<<` markers is error-prone and tedious.

### Objectives
- [x] Automate the detection of Git conflict markers.
- [x] Provide a CLI tool for statistical summary of conflicts.
- [x] Ensure portability using Docker containers.

### Key Features
- **Conflict Detection:** accurate parsing of standard Git markers (`<<<<<<<`, `=======`, `>>>>>>>`).
- **Resilience:** Handles missing files and clean files gracefully.
- **Dockerized:** Runs anywhere without local Python installation.

---

## Technology Stack

- **Language:** Python 3.9
- **Containerization:** Docker & Docker Compose
- **Testing:** Pytest
- **CI/CD:** GitHub Actions (Automated Unit Testing)

---

## Getting Started

### Prerequisites
- Docker Desktop installed and running.
- Git.

### Installation & Usage

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/](https://github.com/)[your-username]/devops-project-merge-conflict-assistant.git
   cd devops-project-merge-conflict-assistant