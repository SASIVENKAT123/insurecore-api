# InsureCore — Insurance Management API

InsureCore is a Django REST Framework backend application for managing insurance plans, customer registrations, and insurance policies.

The application provides RESTful APIs with JWT-based authentication, role-based permissions, and user-specific policy access.

## Features

- **User Registration:** Register customers with password validation and secure password hashing.
- **JWT Authentication:** Generate and refresh access tokens using Simple JWT.
- **Insurance Plans:** Retrieve available insurance plans.
- **Policy Management:** Create, retrieve, update, and delete insurance policies.
- **User-Specific Access:** Customers can access and manage only their own policies.
- **Role-Based Permissions:** Only staff users can create, update, or delete insurance plans.
- **Data Validation:** Validate policy dates, unique policy numbers, and registration details.
- **Django Admin:** Manage insurance plans and policies through the Django administration interface.
- **Automated Testing:** Test API functionality, authentication, permissions, and validation.

## Technology Stack

- Python 3.12
- Django 5.2
- Django REST Framework
- MySQL
- Simple JWT
- python-dotenv

## Project Structure

```text
insurecore/
│
├── accounts/
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   └── tests.py
│
├── insurance/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── permissions.py
│   ├── urls.py
│   ├── admin.py
│   └── tests.py
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── .env.example
├── .gitignore
├── manage.py
└── requirements.txt
```

## Getting Started

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd insurecore
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root using `.env.example` as a reference.

Configure the following variables:

```env
DJANGO_SECRET_KEY=your-secret-key
DJANGO_DEBUG=True

DB_NAME=insurecore_db
DB_USER=your-mysql-username
DB_PASSWORD=your-mysql-password
DB_HOST=localhost
DB_PORT=3306
```

Do not commit your actual `.env` file.

### 5. Configure MySQL

Create the database:

```sql
CREATE DATABASE insurecore_db;
```

Make sure your MySQL server is running and your database credentials are configured correctly.

### 6. Apply migrations

```bash
python manage.py migrate
```

### 7. Create an admin user

```bash
python manage.py createsuperuser
```

### 8. Start the development server

```bash
python manage.py runserver
```

The application will be available at:

`http://127.0.0.1:8000/`

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/accounts/register/` | Register a customer |
| POST | `/api/token/` | Obtain JWT tokens |
| POST | `/api/token/refresh/` | Refresh access token |
| GET | `/api/plans/` | List insurance plans |
| GET | `/api/plans/{id}/` | Retrieve an insurance plan |
| POST | `/api/plans/` | Create an insurance plan (staff only) |
| PUT/PATCH | `/api/plans/{id}/` | Update an insurance plan (staff only) |
| DELETE | `/api/plans/{id}/` | Delete an insurance plan (staff only) |
| GET | `/api/policies/` | List authenticated user's policies |
| POST | `/api/policies/` | Create a policy |
| GET | `/api/policies/{id}/` | Retrieve own policy |
| PUT/PATCH | `/api/policies/{id}/` | Update own policy |
| DELETE | `/api/policies/{id}/` | Delete own policy |

## Authentication

InsureCore uses JSON Web Tokens (JWT) through Simple JWT.

Obtain tokens by sending a POST request to:

`/api/token/`

Example request:

```json
{
    "username": "your_username",
    "password": "your_password"
}
```

Use the returned access token in protected API requests:

```http
Authorization: Bearer <access_token>
```

## Running Tests

Run the complete automated test suite:

```bash
python manage.py test
```

The project currently includes **19 automated tests** covering registration, authentication, permissions, policy ownership, and data validation.

## Admin Panel

Access the Django administration panel:

`http://127.0.0.1:8000/admin/`

Staff users can manage insurance plans and policies through the admin interface.

## Current Scope

InsureCore currently focuses on backend functionality, API design, authentication, authorization, and database operations.

It is a learning and portfolio project and is not yet intended for production deployment.