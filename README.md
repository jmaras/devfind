# devfind - Developer Matchmaking Platform

**A Flask-powered web application that connects software developers based on their technical skills**

devfind is a developer networking platform designed to help programmers find collaborators, project partners, and like-minded professionals. Built as CS50x's final project, it demonstrates modern web development practices with Flask.

## 🚀 Key Features

- **Skill-based matching** - Connect developers through shared technical expertise
- **User profiles** - Comprehensive developer profiles with skills, availability, and contact info
- **Smart search** - Filter developers by specific skills and technologies
- **Responsive design** - Optimized for desktop and mobile using Bootstrap 5.3
- **Secure authentication** - Password hashing and session management

## 💻 Technology Stack

- **Backend**: Flask (Python)
- **Database**: SQLite
- **Frontend**: HTML5, CSS3, Bootstrap 5.3, Jinja2
- **Security**: Werkzeug password hashing, Flask sessions

## 🛠️ Installation & Setup

```bash
# Clone the repository
git clone https://github.com/jmaras/devfind.git
cd devfind

# Install dependencies
pip install -r requirements.txt

# Set environment variable
export SECRET_KEY="your-secret-key-here"

# Run the application
python app.py
```

Visit <http://localhost:5000> to access the application.

## 📁 Project Structure

**Core Files:**
- `app.py` - Main Flask application
- `skills.py` - Skill categories configuration  
- `devfind.db` - SQLite database

**Templates:**
- `templates/layout.html` - Base template
- `templates/index.html` - Homepage
- `templates/register.html` - User registration
- `templates/login.html` - User login
- `templates/profile.html` - User profile management
- `templates/search.html` - Developer search
- `templates/search_results.html` - Developer search results
- `templates/user_profile.html` - Other users view

**Static Files:**
- `static/styles.css` - Custom styling

## 🎯 How It Works

1. **Register** - Create your developer account
2. **Build Profile** - Add your skills, experience, and contact information
3. **Search** - Find developers with complementary or matching skills
4. **Connect** - View detailed profiles and reach out for collaboration

---

**CS50x**: This project was submitted as the final project for Harvard's CS50x course.
