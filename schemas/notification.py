import abc
import datetime
import uuid


class Notification(abc.ABC):
    def __init__(self, meta, sender_id):
        self.id = uuid.uuid4()
        self.meta = meta
        self.created_on = datetime.datetime.now()
        self.sender_id = sender_id
