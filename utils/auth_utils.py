
from functools import wraps
from flask import request
from config.settings import get_config
from config.constants import HTTPStatus, Messages, Headers

# Load configuration
config = get_config()


def is_valid_token(token):
    """
    Validate authentication token.
    
    Args:
        token (str): Token to validate
        
    Returns:
        bool: True if token is valid, False otherwise
    """
    if not token:
        return False
    
    # In production, this should validate JWT tokens or check against database
    return token == config.AUTH_TOKEN


def get_token_from_request():
    """
    Extract token from request headers.
    
    Returns:
        str or None: Token if found, None otherwise
    """
    return request.headers.get(Headers.AUTHORIZATION)


def validate_token():
    """
    Validate token from current request.
    
    Returns:
        tuple: (is_valid: bool, error_response: dict or None)
    """
    token = get_token_from_request()
    
    if not token:
        return False, {
            'message': Messages.UNAUTHORIZED_NO_TOKEN
        }, HTTPStatus.UNAUTHORIZED
    
    if not is_valid_token(token):
        return False, {
            'message': Messages.UNAUTHORIZED_INVALID_TOKEN
        }, HTTPStatus.UNAUTHORIZED
    
    return True, None, None


def require_auth(f):
    """
    Decorator to require authentication for endpoints.
    
    Usage:
        @require_auth
        def get(self):
            # Your code here
    
    MEJORA: Usando decorador (Decorator Pattern):
    - Elimina código duplicado de validación en cada método
    - Hace el código más limpio y legible
    - Separa concerns: autenticación vs lógica de negocio
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        is_valid, error_response, status_code = validate_token()
        
        if not is_valid:
            return error_response, status_code
        
        return f(*args, **kwargs)
    
    return decorated_function


class AuthenticationError(Exception):
    """Custom exception for authentication errors."""
    
    def __init__(self, message, status_code=HTTPStatus.UNAUTHORIZED):
        super().__init__(message)
        self.message = message
        self.status_code = status_code
    
    def to_dict(self):
        """Convert exception to dictionary for JSON response."""
        return {'message': self.message}