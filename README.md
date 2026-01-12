# Invoice Recovery Case Tracker

A mini internal CRM built to manage clients, unpaid invoices, and invoice recovery progress.  
This project simulates an internal tool used by a B2B credit and invoice recovery company to track invoice recovery cases and follow-up activities.


## Tech Stack
- Backend: Python (FastAPI)
- Frontend: Node.js (Express + EJS)
- Database: SQLite
- ORM: SQLAlchemy



## Features
- Create and manage clients
- Create invoice recovery cases linked to clients
- View all cases in a dashboard
- View individual case details
- Track case status (New, In Follow-up, Partially Paid, Closed)
- Record last follow-up notes
- Simple and clean UI for internal use



## Project Structure
invoice-recovery-tracker
├── backend
├── frontend
├── db
├── screenshots
└── README.md


## Setup Instructions

### Backend Setup
```bash
cd backend
python -m venv venv
source venv/Scripts/activate   # For Git Bash on Windows
pip install -r requirements.txt
python -m uvicorn main:app --reload

Backend runs at:
http://localhost:8000

Swagger API documentation:
http://localhost:8000/docs

Frontend Setup
cd frontend
npm install
node app.js

Frontend runs at:
http://localhost:3000/cases


API Endpoints
Client APIs

POST /clients – Create a new client
GET /clients – List all clients

Case APIs

POST /cases – Create a new invoice recovery case
GET /cases – List all cases
GET /cases/{id} – View case details
PATCH /cases/{id} – Update case status or follow-up notes


Database Schema

The relational database schema is provided in:
db/schema.sql

Tables:

clients
cases (linked to clients using foreign key)

Screenshots

UI screenshots are available in the screenshots/ folder:
Case List Page
Case Create Page
Case Detail Page

Notes:
The UI is intentionally kept simple to focus on core functionality.
Dummy data is used for demonstration purposes.
SQLite is used for ease of setup and portability.


Author:
Kalpana Shetty
