"""Authentication service for user validation."""

from . import config


class AuthenticationService:
    """Handles user authentication using credentials from environment or config.
    
    Single Responsibility: Only responsible for authenticating users.
    """

    def __init__(self, username: str = None, password: str = None):
        """Initialize with optional custom credentials.
        
        Args:
            username: User to authenticate (defaults to config.DEFAULT_USERNAME)
            password: Password for authentication (defaults to config.DEFAULT_PASSWORD)
        """
        self.username = username or config.DEFAULT_USERNAME
        self.password = password or config.DEFAULT_PASSWORD

    def authenticate(self, provided_username: str, provided_password: str) -> bool:
        """Validate user credentials.
        
        Args:
            provided_username: Username provided by user
            provided_password: Password provided by user
            
        Returns:
            True if credentials match, False otherwise
        """
        return (
            provided_username == self.username
            and provided_password == self.password
        )
