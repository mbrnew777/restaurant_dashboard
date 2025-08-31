from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from django.http import HttpResponse, JsonResponse
import csv
import mysql.connector
import os
from datetime import datetime
from .utils import extract_common_complaint
import json

# MySQL connection helper
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="123456",
        database="restaurant_db"
    )

# Dashboard view
def dashboard(request):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    # Insights
    cursor.execute("SELECT COUNT(*) as total_reviews FROM reviews")
    total_reviews = cursor.fetchone()['total_reviews']

    cursor.execute("SELECT AVG(rating) as avg_rating FROM reviews")
    avg_rating = round(cursor.fetchone()['avg_rating'], 2)

    cursor.execute("SELECT COUNT(*) as neg_count FROM reviews WHERE rating <= 2")
    neg_count = cursor.fetchone()['neg_count']
    percent_negative = (neg_count / total_reviews) * 100 if total_reviews else 0

    cursor.execute("SELECT review_text FROM reviews")
    all_reviews = [row['review_text'] for row in cursor.fetchall()]
    common_complaint = extract_common_complaint(all_reviews)

    cursor.close()
    conn.close()

    context = {
        "total_reviews": total_reviews,
        "avg_rating": avg_rating,
        "percent_negative": round(percent_negative, 2),
        "common_complaint": common_complaint,
    }
    return render(request, "reviews/dashboard.html", context)


# Export reviews API (CSRF exempt)
@csrf_exempt
def export_reviews(request):
    if request.method == "POST":
        data = json.loads(request.body)
        min_rating = data.get("min_rating", 1)
        max_rating = data.get("max_rating", 5)

        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute(
            "SELECT * FROM reviews WHERE rating BETWEEN %s AND %s",
            (min_rating, max_rating)
        )
        rows = cursor.fetchall()
        cursor.close()
        conn.close()

        # Save CSV to Desktop/CSV
        desktop_path = os.path.join(os.path.expanduser("~"), "Desktop")
        csv_folder = os.path.join(desktop_path, "CSV")
        os.makedirs(csv_folder, exist_ok=True)

        # Short filename: DD_MM_YYYY_HHMMSS.csv
        timestamp = datetime.now().strftime("%d_%m_%Y_%H%M%S")
        file_name = f"{timestamp}.csv"
        file_path = os.path.join(csv_folder, file_name)

        with open(file_path, "w", newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(["review_id", "customer_name", "review_text", "rating", "date"])
            for row in rows:
                writer.writerow([row["review_id"], row["customer_name"], row["review_text"], row["rating"], row["date"]])

        # Return CSV as download
        response = HttpResponse(content_type="text/csv")
        response['Content-Disposition'] = f'attachment; filename="{file_name}"'
        with open(file_path, "rb") as f:
            response.write(f.read())

        print(f"CSV saved automatically: {file_path}")
        return response

    return JsonResponse({"error": "Only POST allowed"}, status=400)
