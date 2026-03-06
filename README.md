# 📚 Library Management API

A REST API service for managing book borrowings in a library. This project is built using **Django REST Framework**, utilizes **PostgreSQL** as the primary database, and is fully containerized with **Docker**.

## 🚀 Key Features

* **Borrowing Management**: Create, view, and handle book borrowings.
* **Inventory Control**: Automatically decrements book inventory upon borrowing and increments it upon return.
* **Telegram Notifications**: Real-time alerts sent to administrators via Telegram when a new borrowing is created.
* **Cost Calculation**: Automatic calculation of `total_cost` based on borrowing duration and the book's `daily_fee`.
* **Security & Permissions**: Access restricted to authenticated users; admin-only access for updating actual return dates.

## 🛠 Tech Stack

* **Python 3.12**
* **Django 6.0.3**
* **Django REST Framework**
* **PostgreSQL** (Database)
* **Docker & Docker Compose** (Containerization)
* **Requests** (For Telegram API integration)

---

## ⚙️ Setup and Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/library-api.git
cd library-api

```

### 2. Configure Environment Variables

Create a `.env` file in the root directory and add the following configuration:

```env
POSTGRES_DB=POSTGRES_DB
POSTGRES_USER=POSTGRES_USER
POSTGRES_PASSWORD=POSTGRES_PASSWORD

DB_NAME=DB_NAME
DB_USER=DB_USER
DB_PASS=DB_PASS
DB_HOST=DB_HOST
DB_PORT=DB_PORT

TOKEN=TOKEN
CHAT_ID=CHAT_ID
```

### 3. Run with Docker Compose

Build the images and start the containers (this will also initialize the database):

```bash
docker-compose up --build

```

### 4. Database Migrations and Superuser

Once the containers are running, open a new terminal and execute:

```bash
# Run migrations
docker-compose exec app python manage.py migrate

# Create an admin account
docker-compose exec app python manage.py createsuperuser

```

The API will be available at: [http://localhost:8000/api/](https://www.google.com/search?q=http://localhost:8000/api/)

---

## 📡 API Endpoints

| Method | Endpoint | Description | Access |
| --- | --- | --- | --- |
| `GET` | `/api/books/` | List all available books | Public/Authorized |
| `POST` | `/api/borrowings/` | Create a new borrowing | Authorized |
| `GET` | `/api/borrowings/` | List my borrowings (or all for staff) | Authorized |
| `PATCH` | `/api/borrowings/<id>/` | Update borrowing (e.g., mark as returned) | Staff Only |

---

## 🔔 Business Logic & Signals

The project utilizes **Django Signals** to automate workflows:

* **Post-save Signal**: Whenever a `BorrowingOrder` is created, a signal triggers an asynchronous-style request to the Telegram Bot API to notify the admin.
* **Atomic Transactions**: Book inventory updates are handled within the model's `save()` method to ensure data integrity and prevent race conditions.
