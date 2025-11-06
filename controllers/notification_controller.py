from services.notification_providers.notification_provider import NotificationProvider


class NotificationController:
    def __init__(self):
        self.notification_providers = []

    def validate_notification_provider(self,notification_provider):
        pass

    def register_notification_provider(self,notification_provider):
        if not self.validate_notification_provider(notification_provider):
            raise Exception("not a valid provider")
        self.notification_provider=notification_provider


    def send_email_notifications(self,notifications):
        self.notification_provider.send_bulk_email_notifications(notifications)

    def send_push_notifications(self,notifications):
        self.notification_provider.send_bulk_push_notifications(notifications)

    def send_sms_notifications(self,notifications):
        self.notification_provider.send_bulk_sms_notifications(notifications)





# abstract class Notification_Event
#     # notify()
# # notification
#
#
# OTP event implements notification_event
# notify




# notify(sms,email,push,notificaion)