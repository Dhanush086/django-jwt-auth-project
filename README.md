# Django JWT Authentication and API Documentation

## Project Description

<<<<<<< HEAD
This project is a REST API built using Django REST Framework and PostgreSQL. It implements JWT-based authentication, role-based authorization, and external REST API integration.
=======
This project is a REST API built using Django REST Framework and PostgreSQL. It implements JWT-based authentication, role-based authorization, API documentation, API versioning, pagination, filtering, searching, and ordering.
>>>>>>> ee43f78 (Add API documentation and versioning)

Users can register, log in, obtain and refresh JWT tokens, and access protected API endpoints. Admin users have access to restricted endpoints, while regular users have limited permissions.

The project also integrates with the JSONPlaceholder public REST API to retrieve external user data using Python's requests library. It includes response validation, timeout handling, and error handling for external API failures.

## Technologies Used

- Python
- Django
- Django REST Framework
- PostgreSQL
- Django REST Framework Simple JWT
- drf-spectacular
- django-filter
- psycopg
- python-dotenv
- Requests
- Postman

## API Documentation

This project uses **drf-spectacular** to generate OpenAPI documentation.

### Documentation URLs

| Documentation | URL |
|---|---|
| Swagger UI | `http://127.0.0.1:8000/api/docs/` |
| ReDoc | `http://127.0.0.1:8000/api/redoc/` |
| OpenAPI Schema | `http://127.0.0.1:8000/api/schema/` |

Swagger UI allows users to explore API endpoints, view request and response details, and test API requests.

### Authentication in Swagger

1. Open Swagger UI.
2. Click the Authorize button.
3. Enter a valid JWT access token.
4. Click Authorize.
5. Test protected endpoints.

Authentication uses the Bearer token scheme.

## API Endpoints

| Method | Endpoint | Description | Access |
|---|---|---|---|
| POST | `/api/accounts/register/` | Register a new user | Public |
| POST | `/api/accounts/login/` | Obtain JWT tokens | Public |
| POST | `/api/accounts/token/refresh/` | Refresh access token | Public |
| GET | `/api/accounts/profile/` | View user profile | Authenticated |
| GET | `/api/accounts/admin-dashboard/` | Access admin dashboard | Admin only |
| GET | `/api/accounts/external-users/` | Retrieve external users | Authenticated |
| GET | `/api/accounts/users/` | Retrieve local users | Admin only |

## API Versioning

URL-based API versioning is implemented using Django REST Framework's URLPathVersioning.

### Version 1

`/api/v1/accounts/profile/`

Returns the original user profile response.

### Version 2

`/api/v2/accounts/profile/`

Returns an updated response structure with nested user information and account status.

Version 1 is preserved for backward compatibility, while Version 2 demonstrates a breaking response structure change.

## Pagination, Filtering, Searching and Ordering

The local users endpoint supports pagination, filtering, searching, and ordering.

Endpoint:

`GET /api/v1/accounts/users/`

### Pagination

`GET /api/v1/accounts/users/?page=2`

The default page size is 5 users.

### Searching

`GET /api/v1/accounts/users/?search=admin`

Searches users by username and email.

### Ordering

`GET /api/v1/accounts/users/?ordering=username`

Sorts users by username.

Use `ordering=-username` for reverse alphabetical order.

### Filtering

`GET /api/v1/accounts/users/?is_staff=true`

Filters users by staff status.

Other supported field:

`is_superuser`

Only admin users can access this endpoint.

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

6. Create a `.env` file in the project root and configure:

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
- Admin users can access admin-only endpoints.
- Unauthorized requests return `401 Unauthorized`.
- Authenticated users without sufficient permissions receive `403 Forbidden`.

## Security

- User passwords are securely hashed using Django's built-in password hashing.
- Sensitive configuration values are stored in environment variables.
- The `.env` file is excluded from Git using `.gitignore`.
- Passwords are not included in API responses.
- The local users endpoint is restricted to admin users.

## External API Integration

This project integrates with the JSONPlaceholder public REST API to retrieve external user data.

### External API Used

- API: JSONPlaceholder
- Method: GET
- External Endpoint: https://jsonplaceholder.typicode.com/users

### Django Integration Endpoint

- Method: GET
- Endpoint: `/api/accounts/external-users/`
- Authentication: JWT Bearer Token required

### Features

- Fetches external user data using Python Requests.
- Uses a configurable API URL from environment variables.
- Implements a 10-second request timeout.
- Validates the external JSON response.
- Handles HTTP errors and connection failures.
- Returns safe error messages.

### Example Responses

- `200 OK`: Returns a list of external users.
- `401 Unauthorized`: Authentication credentials are missing or invalid.
- `503 Service Unavailable`: External API is unavailable.


- `200 OK`: Returns a list of external users.
- `401 Unauthorized`: Authentication credentials are missing or invalid.
- `503 Service Unavailable`: External API is unavailable.

## Postman Test Evidence

The following screenshots demonstrate the external API integration and authentication/error handling tests.

### 1. Successful API Request
![Successful API Request](screenshots/01-successful-api.png.png)

### 2. Unauthorized Request
![Unauthorized Request](screenshots/02-successful-api.png.png)

### 3. External API Failure
![External API Failure - 503 Service Unavailable](screenshots/03-successful-api.png.png)

All screenshots are available in the `screenshots/` folder.

## Schema Validation

The OpenAPI schema can be generated and validated using:

```bash
python manage.py spectacular --validate --file schema.yml
```

The generated schema is available in `schema.yml`.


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
=======
## Schema Validation

The OpenAPI schema can be generated and validated using:

```bash
python manage.py spectacular --validate --file schema.yml
```

The generated schema is available in `schema.yml`.
>>>>>>> ee43f78 (Add API documentation and versioning)

