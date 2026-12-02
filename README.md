
# 🌿 TaskFlow Zen — Mindful Productivity Platform

A modern full-stack productivity and task management application designed to promote mindful goal-setting, healthy habits, and balanced productivity.

**Less stress. More progress.**

## 🚀 Live Demo

[Launch TaskFlow Zen](https://taskflow-task-management-system-97q8.onrender.com/)

> Hosted on Render's free tier. The initial load may take longer after inactivity.

## ✨ Key Features

- 🌱 Modern wellness-inspired dashboard
- 🎯 Create, manage and delete personal goals
- 📊 Real-time circular progress visualization
- 🏆 Gamified task completion and small wins
- 💚 Motivational messages based on progress
- 🚦 Low, Medium and High priority management
- 🔍 Advanced task status filtering
- 💾 SQLite database integration
- 📱 Responsive mobile and desktop interface
- 🎨 Nature-inspired graphics and smooth animations
- 🔗 REST API with input validation

## 🛠️ Technology Stack

| Technology | Purpose |
| --- | --- |
| Python | Backend development |
| Flask | Web application framework |
| SQLite | Database management |
| HTML5 | Frontend structure |
| CSS3 | Responsive UI and animations |
| JavaScript | Dynamic functionality |
| REST API | Client-server communication |
| Gunicorn | Production WSGI server |
| Render | Cloud deployment |
| Git & GitHub | Version control |

## 🏗️ System Architecture

Browser → HTML, CSS, JavaScript → Flask REST API → SQLite Database

The frontend communicates with the Flask backend through REST API endpoints, enabling dynamic task management and real-time progress updates.

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.10 or higher
- Git
- Web browser

### Clone the repository

```bash
git clone https://github.com/atharvakanase01-gif/TaskFlow-Task-Management-System.git
cd TaskFlow-Task-Management-System
```

### Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Run the application

```bash
python app.py
```

Open your browser and visit:

http://127.0.0.1:5000

The SQLite database is initialized automatically.

## 🧪 Automated Testing

Run the included API tests:

```bash
python -m unittest discover -s tests -v
```

## 🔌 REST API Endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | /api/tasks | Retrieve all tasks |
| POST | /api/tasks | Create a new task |
| PATCH | /api/tasks/{id} | Update completion status |
| DELETE | /api/tasks/{id} | Delete a task |

The backend implements input validation and parameterized SQL queries.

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

## ☁️ Cloud Deployment

The application is deployed on Render using Python and Gunicorn.

Build command:

```bash
pip install -r requirements.txt gunicorn
```

Start command:

```bash
gunicorn "app:create_app()"
```

## 📌 Future Enhancements

- User authentication and registration
- AI-powered productivity recommendations
- Daily habit tracking
- Mood and wellness tracking
- Water intake tracking
- Productivity streaks and achievements
- Weekly and monthly analytics
- Kanban board
- PostgreSQL database integration
- Personalized user dashboards
- Dark mode
- Docker and CI/CD integration

## 📚 Learning Outcomes

This project demonstrates practical experience in:

- Full-stack software development
- REST API design and implementation
- Database integration and CRUD operations
- Responsive frontend development
- Software testing and debugging
- Git and GitHub workflows
- Cloud application deployment

## ⚠️ Project Limitations

TaskFlow Zen is an educational portfolio demonstration.

The current version does not include user authentication. Visitors share the same task workspace, and stored data may reset when the free hosting instance restarts.

Do not enter confidential or sensitive personal information.

## 👨‍💻 Developer

**Atharva Kanase**

Aspiring Software Developer | Python | Full Stack Development | Generative AI

[GitHub Profile](https://github.com/atharvakanase01-gif)

---

🌱 Breathe. Focus. Grow.

⭐ If you find this project useful, consider starring the repository.
