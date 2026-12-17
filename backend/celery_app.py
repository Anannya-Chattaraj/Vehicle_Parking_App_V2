from celery import Celery
from app import app
import time
from Controllers.models import Reserve_Parking_Spot, User, Parking_Lot
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
from email.mime.text import MIMEText
import os
from datetime import datetime, timedelta

SMTP_HOST = 'localhost'
SMTP_PORT = 1025 
FROM_EMAIL = 'superuser_admin@gmail.com'

def send_email(to_email, subject, body, attachment_path=None):
    msg = MIMEMultipart()
    msg['Subject'] = subject
    msg['From'] = FROM_EMAIL
    msg['To'] = to_email

    msg.attach(MIMEText(body, 'plain'))

    if attachment_path:
        with open(attachment_path, 'rb') as f:
            part = MIMEBase('application', 'octet-stream')
            part.set_payload(f.read())
        encoders.encode_base64(part)
        part.add_header('Content-Disposition', f'attachment; filename=\"{os.path.basename(attachment_path)}\"')
        msg.attach(part)

    with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
        server.sendmail(FROM_EMAIL, [to_email], msg.as_string())
    print(f"Email sent to {to_email}")

celery = Celery(
    'tasks',
    broker='redis://localhost:6379/0',
)

celery.conf.update(
    timezone='Asia/Kolkata',
    enable_utc=False
    )

@celery.task
def generate_csv(user_id):
    with app.app_context():
        reservations = Reserve_Parking_Spot.query.filter_by(user_id=user_id).all()
        csv_content = "reservation_id,spot_id,booking_timestamp,release_timestamp,parking_cost,vehicle_number\n"
        for reservation in reservations:
            csv_content += f"{reservation.id},{reservation.spot_id},{reservation.booking_timestamp},{reservation.release_timestamp},{reservation.parking_cost},{reservation.vehicle_number}\n"


        base_dir = os.path.dirname(os.path.abspath(__file__))
        csv_dir = os.path.join(base_dir, 'csv')
        if not os.path.exists(csv_dir):
            os.makedirs(csv_dir)

        csv_file_path = os.path.join(csv_dir, f'user_{user_id}_reservations.csv')
        with open(csv_file_path, 'w') as f:
            f.write(csv_content)

        user = User.query.filter_by(id=user_id).first()
        print("CSV file generated successfully!")
        send_email(
            to_email=user.email,
            subject="Your Parking Reservations CSV",
            body="Please find the attached CSV file with your parking reservations.",
            attachment_path=csv_file_path
        )
    return csv_content

@celery.task
def send_daily_reminder():
    with app.app_context():
        # Get all users
        users = User.query.all()

        for user in users:
            last_booking = Reserve_Parking_Spot.query.filter_by(user_id=user.id).order_by(Reserve_Parking_Spot.booking_timestamp.desc()).first()
            booked_today = False
            if last_booking is not None and getattr(last_booking, 'booking_timestamp', None) is not None:
                 booked_today = last_booking.booking_timestamp.date() == datetime.now().date()
            if not booked_today:
                send_email(
                    to_email=user.email,
                    subject="Daily Parking Reminder",
                    body="This is a reminder to book your parking spot for today!"
                )
        return "Daily reminders sent."
    
@celery.task
def send_monthly_activity_report():
    with app.app_context():
        users = User.query.all()
        now = datetime.now()
        month_start = datetime(now.year, now.month, 1)
        for user in users:
            # Get all bookings for this user in the current month
            bookings = Reserve_Parking_Spot.query.filter(
                Reserve_Parking_Spot.user_id == user.id,
                Reserve_Parking_Spot.booking_timestamp >= month_start
            ).all()
            total_bookings = len(bookings)
            total_amount = 0
            for b in bookings:
                total_amount += (b.parking_cost or 0)
            # Compose HTML report
            html = f"""
            <h2>Monthly Parking Activity Report</h2>
            <p><strong>Total Bookings:</strong> {total_bookings}</p>
            <p><strong>Total Amount Spent:</strong> ₹{total_amount:.2f}</p>
            <h3>Parking Details</h3>
            <table border='1' cellpadding='5' cellspacing='0'>
                <tr><th>Spot ID</th><th>Booking Time</th><th>Release Time</th><th>Cost</th></tr>
                {''.join([f'<tr><td>{b.spot_id}</td><td>{b.booking_timestamp}</td><td>{b.release_timestamp or 0}</td><td>{b.parking_cost or 0}</td></tr>' for b in bookings])}
            </table>
            """
            # Send email with HTML report as body
            msg = MIMEMultipart()
            msg['Subject'] = f"Your Monthly Parking Activity Report - {now.strftime('%B %Y')}"
            msg['From'] = FROM_EMAIL
            msg['To'] = user.email
            msg.attach(MIMEText(html, 'html'))
            with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
                server.sendmail(FROM_EMAIL, [user.email], msg.as_string())
            print(f"Sent monthly report to {user.email}")
        return "Monthly activity reports sent."

from celery.schedules import crontab
celery.conf.beat_schedule = {
    'send-daily-reminder': {
        'task': 'celery_app.send_daily_reminder',
        'schedule': crontab(hour=21, minute=0),  # Every day at 9:00 PM
    },
    'send-monthly-activity-report': {
        'task': 'celery_app.send_monthly_activity_report',
        'schedule': crontab(minute=0, hour=21, day_of_month=1),  # First day of every month at 9:00 PM
    }
}
