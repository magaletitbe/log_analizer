"""
Log Entry - reprezentacja pojedynczego wpisu w logu serwerowym


"""


class LogEntry:

    def __init__(
        self,
        timestamp: str,
        ip_address: str,
        method: str,
        endpoint: str,
        status_code: int,
        response_time: float
    ):

        self.timestamp = timestamp
        self.ip_address = ip_address
        self.method = method
        self.endpoint = endpoint
        self.status_code = status_code
        self.response_time = response_time

    def is_error(self) -> bool:
        return self.status_code >= 400

    def is_slow(self, threshold: float = 1.0) -> bool:
        return self.response_time > threshold

    def __repr__(self) -> str:
        return f"LogEntry({self.ip_address}, {self.method} {self.endpoint}, {self.status_code})"
