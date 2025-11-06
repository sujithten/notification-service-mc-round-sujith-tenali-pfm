from schemas.notification import Notification
from services.notification_providers.notification_provider import NotificationProvider


class NotificationProviderA(NotificationProvider):
    def send_bulk_email_notifications(self, notification: Notification):
        pass

    def send_bulk_push_notifications(self, notification):
        pass

    def send_bulk_sms_notifications(self, notification):
        pass

    def add_notification_channel(self, notification_channel):
        pass