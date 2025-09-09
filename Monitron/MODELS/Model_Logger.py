
class ConsoleStream:
    def __init__(self, logger_func):
        self.logger_func = logger_func

    def write(self, message):
        if message.strip():  # Avoid logging empty lines
            self.logger_func(message.strip())

    def flush(self):
        pass