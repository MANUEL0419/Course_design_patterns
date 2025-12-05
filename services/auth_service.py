
from typing import Optional, Tuple
from config.settings import get_config

config = get_config()


class AuthService:
    """Service for authentication logic."""
    
    def authenticate(self, username: str, password: str) -> Optional[str]:
        """
        Authenticate user and return token.
        
        In production, this should:
        - Hash and verify password
        - Check against database
        - Generate JWT token
        
        Args:
            username: Username
            password: Password
            
        Returns:
            str or None: Token if authenticated, None otherwise
        """
        # TODO: Replace with real authentication
        if username == config.DEFAULT_USERNAME and password == config.DEFAULT_PASSWORD:
            # In production, generate JWT token here
            return config.AUTH_TOKEN
        
        return None
    
    def validate_token(self, token: str) -> bool:
        """
        Validate authentication token.
        
        In production, this should validate JWT token.
        
        Args:
            token: Token to validate
            
        Returns:
            bool: True if valid
        """
        # TODO: Replace with JWT validation
        return token == config.AUTH_TOKEN


# ====================
# BENEFICIOS DE LA CAPA DE SERVICIOS
# ====================
