from abc import ABC

from services.notification_channels.notification_channel import NotificationChannel


class SMSNotificationChannel(NotificationChannel):
    def __init__(self):
        pass

    def send_bulk_notification(self, notification, subscribers):
        pass