# NovaHub

## Smart Resource Sharing Platform

NovaHub is a Python Django-based web application developed to manage and share resources efficiently within an organization or institution. It provides an easy way to manage resources, categories, borrowing requests, reports, and notifications through a modern web interface.

---

## Features

- User Registration & Login
- Dashboard
- Resource Management
- Category Management
- Borrow Request System
- Return Management
- Reports Dashboard
- Notifications
- Responsive User Interface
- SQLite Database

---

## Tech Stack

- Python 3.10
- Django 5
- HTML5
- CSS3
- SQLite
- JavaScript (Basic)

---

## Project Structure

```
NovaHub/
│
├── accounts/
├── borrow/
├── categories/
├── config/
├── core/
├── dashboard/
├── notifications/
├── reports/
├── resources/
├── static/
├── templates/
├── media/
├── manage.py
├── requirements.txt
└── README.md
```

---

## Installation

### Clone the repository

```bash
git clone https://github.com/yourusername/NovaHub.git
```

### Move into project

```bash
cd NovaHub
```

### Install dependencies

```bash
py -m pip install -r requirements.txt
```

### Apply migrations

```bash
python manage.py migrate
```

### Create Superuser

```bash
python manage.py createsuperuser
```

### Run Server

```bash
python manage.py runserver
```

Open:

```
http://127.0.0.1:8000/
```

---

## Modules

### Dashboard
- Overview of resources
- Quick navigation

### Resources
- Add Resource
- Edit Resource
- Delete Resource
- View Resource

### Categories
- Add Category
- Edit Category
- Delete Category

### Borrow
- Borrow Resource
- Approve Request
- Reject Request
- Return Resource

### Reports
- Resource Statistics
- Borrow History
- Search & Filter

### Notifications
- View Notifications
- Mark as Read
- Delete Notification

---

## Database

SQLite3

---

## Future Enhancements

- Email Notifications
- QR Code Support
- Barcode Scanner
- File Upload
- Export Reports to PDF
- Advanced Search
- Dark Mode
- AI-powered Recommendations

---

## Author

**Developer:** Badboy

Computer Science Engineering Student

Python Full Stack Developer

---

## License

This project is developed for educational and portfolio purposes.

© 2026 NovaHub