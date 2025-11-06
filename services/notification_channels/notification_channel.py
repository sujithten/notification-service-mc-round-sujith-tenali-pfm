import abc
from concurrent.futures.thread import ThreadPoolExecutor


class NotificationChannel(abc.ABC):
    def __init__(self,thread_pool_executor):
        # for aysyn notifications
        self.thread_pool_executor=thread_pool_executor

    @abc.abstractmethod
    def send_bulk_notification(self, notification, subscribers):
        pass