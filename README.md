# Simple Banking System API

A secure and simple REST API for banking operations, built with Django and Django REST Framework. This project simulates core banking features like user registration, authentication, and secure money transfers with concurrency handling.

## 🚀 Features

- **User Accounts**: Registration and Login with JWT Authentication.
- **Secure Transfers**: Transfer money between accounts with checks for sufficient funds and self-transfer prevention.
- **Concurrency Safety**: Uses database row-locking (`select_for_update`) to prevent race conditions (double-spending) during simultaneous transactions.
- **Transaction History**: View a list of all sent and received transactions.
- **API Documentation**: Clean JSON responses for all endpoints.

## 🛠️ Tech Stack

- **Python 3.8+**
- **Django**: The web framework for perfectionists with deadlines.
- **Django REST Framework (DRF)**: For building the API.
- **Simple JWT**: For secure token-based authentication.
- **SQLite**: Default database (easy to swap for PostgreSQL).

## ⚙️ Installation & Setup

1.  **Clone the repository**
    ```bash
    git clone <repository-url>
    cd banking
    ```

2.  **Create a virtual environment**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```

3.  **Install dependencies**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Apply migrations**
    ```bash
    python manage.py makemigrations
    python manage.py migrate
    ```

5.  **Create a superuser (optional, for admin panel)**
    ```bash
    python manage.py createsuperuser
    ```

6.  **Run the development server**
    ```bash
    python manage.py runserver
    ```

The API will be available at `http://127.0.0.1:8000/`.

## 🔌 API Endpoints

### Authentication

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `POST` | `/api/register/` | Register a new user |
| `POST` | `/api/login/` | Login and get JWT access/refresh tokens |
| `POST` | `/api/token/refresh/` | Refresh an expired access token |

### Banking Operations

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `POST` | `/api/transfer-money/` | Transfer money to another account. Requires Authentication. |
| `GET` | `/api/transfer-money/` | Get list of transactions (sent & received). Requires Authentication. |

#### Example: Transfer Money
**Request** (`POST /api/transfer-money/`)
Headers: `Authorization: Bearer <your_access_token>`
```json
{
    "receiver_account_number": "ACC123456789",
    "receiver_name": "John Doe",
    "amount": "500.00"
}
```

**Response** (`201 Created`)
```json
{
    "id": 1,
    "sender": {
        "account_number": "ACC987654321",
        "balance": "4500.00",
        "account_type": "SAVINGS"
    },
    "receiver": {
        "account_number": "ACC123456789",
        "balance": "1500.00",
        "account_type": "SAVINGS"
    },
    "amount": "500.00",
    "transaction_type": "TRANSFER",
    "transaction_status": "DEBIT",
    "timestamp": "2023-10-27T10:00:00Z"
}
```

## 🔒 Security Highlights

- **Atomic Transactions**: All balance updates happen inside `transaction.atomic()` blocks.
- **Row Locking**: `select_for_update()` helps lock sender and receiver rows during a transfer, ensuring that money cannot be deducted twice if two requests come in simultaneously.
- **Input Validation**: Strict validation ensures amounts are positive and accounts are valid.

## 🤝 Contributing

1. Fork the project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request
