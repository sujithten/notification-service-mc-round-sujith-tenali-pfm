from schemas.notification import Notification


class InAppNotification(Notification):
    def __init__(self, meta, author_id, receiver_device_id, body):
        super().__init__(meta, author_id)
        self.receiver_device_id = receiver_device_id
        self.body = body
