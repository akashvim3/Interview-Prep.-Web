# 🎓 Interview Prep Web

[![Django Version](https://img.shields.io/badge/Django-5.2+-092E20?style=for-the-badge&logo=django&logoColor=white)](https://www.djangoproject.com/)
[![Bootstrap Version](https://img.shields.io/badge/Bootstrap-5.3-7952B3?style=for-the-badge&logo=bootstrap&logoColor=white)](https://getbootstrap.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](https://opensource.org/licenses/MIT)

**Interview Prep Web** is a premium, full-stack web application designed to help developers master their technical interviews. Featuring a sleek "Glassmorphism" inspired design, it provides a comprehensive suite of tools for practice, progress tracking, and performance analysis.

---

## ✨ Key Features

### 🔐 Authentication & User Management
- **Secure Auth**: Robust login and registration system with password visibility toggles.
- **Extended Profiles**: Personalized user profiles including bio and contact information.
- **Safe Password Management**: Integrated password change and reset flows.

### 📝 Interview Ecosystem
- **Curated Library**: Browse a vast collection of interview sets categorized by technology and difficulty.
- **Dynamic Interface**: A professional, distraction-free environment for taking simulated interviews.
- **Real-time Analytics**: (Coming Soon) Track your performance with detailed statistics and feedback.

### 🎨 Modern UI/UX
- **Split-Pane Layouts**: Premium authentication and contact pages with high-quality visual hierarchies.
- **Responsive Design**: Fully optimized for mobile, tablet, and desktop viewing.
- **Glassmorphism Aesthetics**: Subtle gradients, semi-transparent overlays, and smooth micro-animations.
- **Dark Mode Support**: Seamless toggle between light and dark themes for comfortable late-night sessions.

---

## 🛠️ Technology Stack

| Logic & Backend | Frontend UI | Styling & Assets |
| :--- | :--- | :--- |
| **Django (Python)** | **HTML5 / JavaScript** | **Vanilla CSS3** |
| **Django REST Framework** | **Bootstrap 5.3** | **FontAwesome 6.5** |
| **SQLite (Dev)** | **Google Fonts (Outfit/Inter)** | **Custom CSS Grid/Flex** |

---

## 🚀 Getting Started

### Prerequisites
- Python 3.10 or higher
- pip (Python package manager)

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/akashvim3/interview-prep-web.git
   cd interview-prep-app
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Apply migrations:**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Start the development server:**
   ```bash
   python manage.py runserver
   ```
   Open [http://127.0.0.1:8000](http://127.0.0.1:8000) in your browser.

---

## 📂 Project Structure

```text
├── core/               # Main application logic
│   ├── migrations/     # Database migration files
│   ├── forms.py        # Django forms (Auth & Profile)
│   ├── models.py       # DB Models (Profile, etc.)
│   ├── urls.py         # App-specific routing
│   └── views.py        # Controller logic
├── interview_prep/     # Project configuration (settings, wsgi)
├── static/             # Static assets
│   ├── css/            # Custom styling (main, dark-mode, components)
│   └── js/             # Interactive scripts
├── templates/          # HTML templates
│   ├── base.html       # Base layout
│   └── core/           # Feature-specific templates
└── manage.py           # Django management utility
```

---

## 🗺️ Roadmap
- [ ] **AI-Powered Feedback**: Integrate OpenAI API for automated answer evaluation.
- [ ] **Real-time Timer**: Implement a countdown timer for interview sessions.
- [ ] **Progress Dashboards**: Interactive charts using Chart.js to visualize user growth.
- [ ] **Social Authentication**: Google and GitHub login integration.

---

## 🤝 Contributing
Contributions are what make the open-source community such an amazing place to learn, inspire, and create. Any contributions you make are **greatly appreciated**.

---

## 📜 License
Distributed under the MIT License. See `LICENSE` for more information.

---

Created with ❤️ by [Akash Vimal](https://github.com/akashvim3)
