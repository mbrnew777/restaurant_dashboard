#  Restaurant Dashboard

This Django project builds an **internal dashboard for a restaurant** to analyze customer reviews stored in a MySQL database.  
It provides insights and allows exporting filtered reviews as CSV files.

---

##  Features

- Dashboard with key insights:
  - Total number of reviews
  - Average rating
  - Percentage of negative reviews (rating ≤ 2)
  - Most common complaint keyword
- Export reviews API:
  - POST `/export/` with JSON payload (`min_rating` and `max_rating`)
  - Automatically generates CSV in `Desktop/CSV` folder
  - Returns CSV as download in API response

---

##  Setup Instructions

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/yourusername/restaurant_dashboard.git
cd restaurant_dashboard


2️⃣ Create & Activate Virtual Environment
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate



3️⃣ Install Dependencies
pip install -r requirements.txt




4️⃣ Configure MySQL Database

Update restaurant_dashboard/settings.py with your credentials:

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'restaurant_db',
        'USER': 'restaurant_user',
        'PASSWORD': 'password123',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}


Create the database and user in MySQL:

CREATE DATABASE restaurant_db;
CREATE USER 'restaurant_user'@'localhost' IDENTIFIED BY 'password123';
GRANT ALL PRIVILEGES ON restaurant_db.* TO 'restaurant_user'@'localhost';
FLUSH PRIVILEGES;




5️⃣ Run Migrations
python manage.py makemigrations
python manage.py migrate

6️⃣ Import CSV Data

If you have a CSV of reviews:

python reviews/scripts/import_data.py

7️⃣ Run Server
python manage.py runserver


Open the dashboard:

http://127.0.0.1:8000/dashboard/



📄 Brief Explanation of Logic

Dashboard Logic (dashboard view):

Connects to MySQL database using mysql-connector-python.

Counts total reviews, calculates average rating.

Computes percentage of negative reviews (rating <= 2).

Extracts most common complaint keywords from review_text using a custom utility function.

Export Logic (export_reviews view):

Accepts POST JSON payload with min_rating and max_rating.

Filters reviews from the database based on rating.

Saves the filtered reviews as a CSV file in Desktop/CSV folder with filename DD_MM_YYYY_HHMMSS.csv.

Returns the same CSV as a downloadable file in the API response.