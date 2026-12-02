
# 🌿 TaskFlow Zen — Mindful Productivity Platform

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![Render](https://img.shields.io/badge/Render-000000?style=for-the-badge&logo=render&logoColor=white)

## 🌐 Live Application

[![Launch Application](https://img.shields.io/badge/Launch-TaskFlow_Zen-16866B?style=for-the-badge)](https://taskflow-task-management-system-97q8.onrender.com/)

**Live Website:**
https://taskflow-task-management-system-97q8.onrender.com/

No installation is required to access the live application.

> Hosted on Render's free tier. The initial load may take longer after inactivity.

---

## 📖 About the Project

TaskFlow Zen is a modern full-stack productivity platform designed to help users organize daily tasks, track personal goals and maintain a balanced, mindful approach to productivity.

The application combines a wellness-inspired user interface with a Flask backend, REST APIs and SQLite database integration.

**Less stress. More progress. 🌱**

---

## ✨ Key Features

- 🌿 Premium wellness-inspired user interface
- 🎯 Personal goal and task management
- 📊 Real-time circular progress visualization
- 🏆 Gamified task completion and small wins
- 💚 Motivational progress messages
- 🚦 Priority-based task organization
- 🔍 Task status filtering
- 💾 SQLite database integration
- 📱 Responsive desktop and mobile design
- 🎨 Smooth animations and nature-inspired graphics
- 🔗 REST API integration
- 🧪 Automated API tests
- ☁️ Cloud deployment on Render

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Flask | Web application framework |
| SQLite | Database management |
| HTML5 | Frontend structure |
| CSS3 | Styling and animations |
| JavaScript | Dynamic frontend functionality |
| REST API | Client-server communication |
| Gunicorn | WSGI application server |
| Render | Cloud hosting |
| Git & GitHub | Version control |

---

## 🏗️ System Architecture

```mermaid
graph TD
    A[User Browser] --> B[HTML CSS JavaScript]
    B --> C[Flask REST API]
    C --> D[SQLite Database]
    D --> C
    C --> B
    B --> A
```

The frontend communicates with the Flask backend through REST API endpoints. Task data is stored in SQLite, while JavaScript dynamically updates the dashboard and progress indicators.

---

## 📂 Project Structure

```text
TaskFlow/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── static/
│   ├── app.js
│   └── style.css
├── templates/
│   └── index.html
└── tests/
    └── test_app.py
```

---

## ⚙️ Installation and Local Setup

The live application is already deployed and can be accessed directly:

[Open TaskFlow Zen](https://taskflow-task-management-system-97q8.onrender.com/)

For developers who want to run the source code locally, follow the instructions below.

### 1. Clone the Repository

```bash
git clone https://github.com/atharvakanase01-gif/TaskFlow-Task-Management-System.git
```

### 2. Open the Project Directory

```bash
cd TaskFlow-Task-Management-System
```

### 3. Install Dependencies

Requires Python 3.10 or higher.

```bash
python -m pip install -r requirements.txt
```

### 4. Run the Application

```bash
python app.py
```

The local Flask server runs on port 5000. The SQLite database is initialized automatically.

---

## 🔌 REST API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /api/tasks | Retrieve all tasks |
| POST | /api/tasks | Create a new task |
| PATCH | /api/tasks/{id} | Update task completion |
| DELETE | /api/tasks/{id} | Delete an existing task |

### Sample Task Request

```json
{
    "title": "Practice Python",
    "priority": "High"
}
```

The backend uses input validation and parameterized SQL queries.

---

## 🧪 Automated Testing

Run the included API tests using:

```bash
python -m unittest discover -s tests -v
```

The test suite helps verify task management and REST API functionality.

---

## ☁️ Cloud Deployment

TaskFlow Zen is deployed on Render using Python and Gunicorn.

### Build Command

```bash
pip install -r requirements.txt gunicorn
```

### Start Command

```bash
gunicorn "app:create_app()"
```

### Deployment Workflow

```mermaid
graph LR
    A[Local Development] --> B[Git Commit]
    B --> C[GitHub Repository]
    C --> D[Render Deployment]
    D --> E[Live Application]
```

**Live Application:**

https://taskflow-task-management-system-97q8.onrender.com/

---

## 🚀 Future Enhancements

- [ ] AI-powered productivity recommendations
- [ ] User authentication and registration
- [ ] Personalized user dashboards
- [ ] Daily habit tracker
- [ ] Mood and wellness tracker
- [ ] Water intake tracker
- [ ] Productivity streaks and achievements
- [ ] Weekly and monthly analytics
- [ ] Interactive Kanban board
- [ ] Dark and light mode
- [ ] PostgreSQL cloud database
- [ ] Docker containerization
- [ ] GitHub Actions CI/CD pipeline

---

## 📚 Learning Outcomes

This project demonstrates practical experience in:

- Full-stack software development
- Python backend programming
- REST API architecture
- CRUD operations
- SQL database integration
- Responsive frontend development
- UI/UX design
- Software testing and debugging
- Git version control
- Cloud application deployment

---

## ⚠️ Project Limitations

This application is an educational portfolio project.

The current version uses a shared task workspace without user authentication. Stored data may reset when the free hosting instance restarts.

Users should not enter sensitive or confidential personal information.

---

## 👨‍💻 Developer

**Atharva Kanase**

Aspiring Software Developer | Full Stack Development | Python | Generative AI

[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/atharvakanase01-gif)

---

## ⭐ Support

If you find this project useful, consider giving the repository a star.

**Built with passion for technology, productivity and continuous learning.**

🌱 Breathe. Focus. Grow.
