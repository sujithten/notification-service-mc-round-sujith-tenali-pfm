from schemas.notification import Notification


class SMSNotification(Notification):
    def __init__(self, meta, author_id, receiver_no, sms_body):
        super().__init__(meta, author_id)
        self.receiver_no = receiver_no
        self.sms_body = sms_body
