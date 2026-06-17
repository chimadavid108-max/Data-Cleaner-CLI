class CleanerError(Exception):
    def __init__(self, message="A cleaning error occurred."):
        super().__init__(message)
    
class EmptyDataError(CleanerError):
    pass
    
class InvalidOperationError(CleanerError):
    pass
