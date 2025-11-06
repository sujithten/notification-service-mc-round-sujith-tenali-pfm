from schemas.notification import Notification


class EmailNotification(Notification):
    def __init__(self, meta, created_by, receipt_email, subject, body):
        super().__init__(meta, created_by)
        self.receipt_email = receipt_email
        self.subject = subject
        self.body = body
