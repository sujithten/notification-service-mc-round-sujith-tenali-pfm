import uuid


class User:
    def __init__(self, email, device_id, mobile_no):
        self._id = str(uuid.uuid4())
        self.email = email
        self.device_id = device_id
        self.mobile_no = mobile_no
