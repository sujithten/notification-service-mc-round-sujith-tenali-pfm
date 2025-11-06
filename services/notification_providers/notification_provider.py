import abc

from schemas.notification import Notification


class NotificationProvider(abc.ABC):
    def __init__(self):
        self.notification_channels=[]

    @abc.abstractmethod
    def add_notification_channel(self,notification_channel):
        pass

    @abc.abstractmethod
    def send_bulk_email_notifications(self, notification:Notification):
        pass

    @abc.abstractmethod
    def send_bulk_push_notifications(self, notificatoin):
        pass

    @abc.abstractmethod
    def send_bulk_sms_notifications(self, notification):
        pass
