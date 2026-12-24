# Django JWT Authentication and Authorization API

## Project Description

This project is a REST API built using Django REST Framework and PostgreSQL. It implements JWT-based authentication, role-based authorization, and external REST API integration.

Users can register, log in, obtain and refresh JWT tokens, and access protected API endpoints. Admin users have access to restricted endpoints, while regular users have limited permissions.

The project also integrates with the JSONPlaceholder public REST API to retrieve external user data using Python's `requests` library. It includes response validation, timeout handling, and error handling for external API failures.

## Technologies Used

- Python
- Django
- Django REST Framework
- PostgreSQL
- Django REST Framework Simple JWT
- psycopg
- python-dotenv
- Postman

## API Endpoints

| Method | Endpoint | Description | Access |
|---|---|---|---|
| POST | `/api/accounts/register/` | Register a new user | Public |
| POST | `/api/accounts/login/` | Obtain JWT access and refresh tokens | Public |
| POST | `/api/accounts/token/refresh/` | Refresh access token | Public |
| GET | `/api/accounts/profile/` | View user profile | Authenticated |
| GET | `/api/accounts/admin-dashboard/` | Access admin dashboard | Admin only |

## Installation and Setup

1. Clone the repository:

   ```bash
   git clone <your-github-repository-url>
   ```

2. Navigate to the project folder:

   ```bash
   cd django-jwt-auth-project
   ```

3. Create a virtual environment:

   ```bash
   python -m venv venv
   ```

4. Activate the virtual environment (Windows):

   ```powershell
   venv\Scripts\activate
   ```

5. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

6. Create a `.env` file in the project root and configure these variables:

   ```text
   SECRET_KEY=your-secret-key
   DB_NAME=your-database-name
   DB_USER=your-database-username
   DB_PASSWORD=your-database-password
   DB_HOST=localhost
   DB_PORT=5432
   ```

7. Apply database migrations:

   ```bash
   python manage.py migrate
   ```

8. Start the development server:

   ```bash
   python manage.py runserver
   ```

   ## Authentication and Authorization

- JWT authentication is implemented using Django REST Framework Simple JWT.
- Users must provide a valid access token to access protected endpoints.
- Access tokens are sent using the Bearer authentication scheme.
- Admin users can access the admin dashboard.
- Regular users cannot access admin-only endpoints and receive a `403 Forbidden` response.

## Security

- User passwords are securely hashed using Django's built-in password hashing.
- Sensitive configuration values are stored in environment variables.
- The `.env` file is excluded from Git using `.gitignore`.
- Passwords are not included in API responses.

## External API Integration 

This project integrates with the JSONPlaceholder public REST API to retrieve external user data.

### External API Used
- API: JSONPlaceholder
- Method: GET
- External Endpoint: https://jsonplaceholder.typicode.com/users

### Django Integration Endpoint
- Method: GET
- Endpoint: /api/accounts/external-users/
- Authentication: JWT Bearer Token required

### Features
- Fetches external user data using Python requests.
- Uses a configurable API URL from environment variables.
- Implements a 10-second request timeout.
- Validates the external JSON response.
- Handles HTTP errors and connection failures.
- Returns safe error messages.

### Example Responses

Successful response:
- Status: 200 OK
- Returns a list of external users.

Unauthorized response:

## Postman Test Evidence

The following screenshots demonstrate the external API integration and authentication/error handling tests.

### 1. Successful API Request
![Successful API Request](screenshots/01-successful-api.png.png)

### 2. Unauthorized Request
![Unauthorized Request](screenshots/02-successful-api.png.png)

### 3. External API Failure
![External API Failure - 503 Service Unavailable](screenshots/03-successful-api.png.png)

All screenshots are available in the `screenshots/` folder.
- Status: 401 Unauthorized

External API failure:
- Status: 503 Service Unavailable
- Message: Unable to fetch external users
