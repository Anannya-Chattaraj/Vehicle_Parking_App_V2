# Vehicle Parking App

## Prerequisites
- Python 3.14+
- Node.js & npm
- Redis (for Celery broker)
- MailHog (for local email testing)

## Backend Setup
1. **Navigate to backend folder:**
   ```sh
   cd backend
   ```
2. **Create and activate virtual environment:**
   ```sh
   python3 -m venv .env
   source .env/bin/activate
   ```
3. **Install Python dependencies:**
   ```sh
   pip install -r requirements.txt
   ```
4. **Start Redis server:**
   (Make sure Redis is running on localhost:6379)

5. **Start MailHog (for email testing):**
   ```sh
   mailhog
   ```
   Access MailHog UI at [http://localhost:8025](http://localhost:8025)

6. **Initialize the database:**
   ```sh
   python app.py
   ```
   (This will create the database and tables if not present)

7. **Run Celery worker:**
   ```sh
   celery -A celery_app.celery worker --loglevel=info
   ```

8. **Run Celery beat (for scheduled tasks):**
   ```sh
   celery -A celery_app.celery beat --loglevel=info
   ```

9. **Start Flask backend server:**
   ```sh
   python app.py
   ```

## Frontend Setup
1. **Navigate to frontend folder:**
   ```sh
   cd frontend
   ```
2. **Install Node.js dependencies:**
   ```sh
   npm install
   ```
3. **Run frontend development server:**
   ```sh
   npm run dev
   ```
   The app will be available at [http://localhost:5173](http://localhost:5173)

## Usage
- Access the frontend at [http://localhost:5173](http://localhost:5173)
- Backend API runs at [http://localhost:5000](http://localhost:5000)
- Check emails sent by the app in MailHog UI ([http://localhost:8025](http://localhost:8025))
