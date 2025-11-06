from schemas.email_notification import EmailNotification
from services.notification_channels.notification_channel import NotificationChannel


class EmailNotificationChannel(NotificationChannel):

    def __init__(self):
        pass

    def send_email(self,notification:EmailNotification,email):
        # will be send async
        print(f"sending {notification.subject} email notification to {email}")

    def send_bulk_notification(self, notification, subscribers):
        pass

