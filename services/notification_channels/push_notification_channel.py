from services.notification_channel import NotificationChannel


class PushNotificationChannel(NotificationChannel):

    def send_sms(self,notification,receiver_no):
        pass

    def send_notification(self, notification, subscribers):
        pass