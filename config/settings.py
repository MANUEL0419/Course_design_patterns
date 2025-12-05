"""
Configuration module for the application.
Centralizes all configuration values to avoid hardcoded values throughout the code.

MEJORAS:
- Elimina valores hardcodeados dispersos en el código
- Facilita cambios de configuración sin modificar código
- Permite diferentes configuraciones por ambiente (dev, prod)
- Sigue el principio DRY (Don't Repeat Yourself)
"""

import os

class Config:
    """Base configuration class with default values."""
    
    # Database settings
    DATABASE_PATH = os.getenv('DATABASE_PATH', 'db.json')
    DATABASE_BACKUP_PATH = os.getenv('DATABASE_BACKUP_PATH', 'db_bck.json')
    
    # Authentication settings
    SECRET_KEY = os.getenv('SECRET_KEY', 'your-secret-key-change-in-production')
    AUTH_TOKEN = os.getenv('AUTH_TOKEN', 'abcd1234')
    
    # Default credentials (should be moved to database in production)
    DEFAULT_USERNAME = os.getenv('DEFAULT_USERNAME', 'student')
    DEFAULT_PASSWORD = os.getenv('DEFAULT_PASSWORD', 'desingp')
    
    # API settings
    DEBUG = os.getenv('FLASK_DEBUG', 'True').lower() == 'true'
    HOST = os.getenv('FLASK_HOST', '127.0.0.1')
    PORT = int(os.getenv('FLASK_PORT', 5000))
    
    # Pagination settings
    DEFAULT_PAGE_SIZE = 20
    MAX_PAGE_SIZE = 100


class DevelopmentConfig(Config):
    """Development environment configuration."""
    DEBUG = True


class ProductionConfig(Config):
    """Production environment configuration."""
    DEBUG = False
    # In production, these should come from environment variables
    AUTH_TOKEN = os.getenv('AUTH_TOKEN')
    SECRET_KEY = os.getenv('SECRET_KEY')


class TestingConfig(Config):
    """Testing environment configuration."""
    TESTING = True
    DATABASE_PATH = 'test_db.json'


# Configuration dictionary
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}


def get_config(env=None):
    """
    Get configuration based on environment.
    
    Args:
        env (str): Environment name (development, production, testing)
        
    Returns:
        Config: Configuration class for the specified environment
    """
    if env is None:
        env = os.getenv('FLASK_ENV', 'development')
    
    return config.get(env, config['default'])


# ====================
# FILE: config/constants.py
# ====================
"""
Constants module for the application.
Defines all magic strings and numbers used throughout the application.

MEJORAS:
- Elimina "magic numbers" y "magic strings"
- Facilita mantenimiento y cambios
- Previene errores de tipeo en strings
- Documenta significado de valores especiales
"""

class HTTPStatus:
    """HTTP status codes used in the application."""
    OK = 200
    CREATED = 201
    BAD_REQUEST = 400
    UNAUTHORIZED = 401
    FORBIDDEN = 403
    NOT_FOUND = 404
    INTERNAL_SERVER_ERROR = 500


class Messages:
    """User-facing messages."""
    
    # Authentication messages
    UNAUTHORIZED_NO_TOKEN = 'Unauthorized: access token not found'
    UNAUTHORIZED_INVALID_TOKEN = 'Unauthorized: invalid token'
    LOGIN_SUCCESS = 'Login successful'
    LOGIN_FAILED = 'Invalid credentials'
    
    # Product messages
    PRODUCT_NOT_FOUND = 'Product not found'
    PRODUCT_ADDED = 'Product added successfully'
    PRODUCT_UPDATED = 'Product updated successfully'
    PRODUCT_DELETED = 'Product deleted successfully'
    
    # Category messages
    CATEGORY_NOT_FOUND = 'Category not found'
    CATEGORY_ADDED = 'Category added successfully'
    CATEGORY_DELETED = 'Category deleted successfully'
    CATEGORY_ALREADY_EXISTS = 'Category already exists'
    CATEGORY_NAME_REQUIRED = 'Category name is required'
    
    # Favorite messages
    FAVORITE_ADDED = 'Product added to favorites'
    FAVORITE_REMOVED = 'Product removed from favorites'
    
    # Validation messages
    FIELD_REQUIRED = '{field} is required'
    INVALID_VALUE = 'Invalid value for {field}'
    
    # Database messages
    DB_ERROR = 'Database error occurred'
    DB_FILE_NOT_FOUND = 'Database file not found'


class DatabaseKeys:
    """Keys used in JSON database."""
    PRODUCTS = 'products'
    CATEGORIES = 'categories'
    FAVORITES = 'favorites'
    
    # Entity fields
    ID = 'id'
    NAME = 'name'
    PRICE = 'price'
    CATEGORY = 'category'
    USER_ID = 'user_id'
    PRODUCT_ID = 'product_id'


class Headers:
    """HTTP header names."""
    AUTHORIZATION = 'Authorization'
    CONTENT_TYPE = 'Content-Type'


class QueryParams:
    """Query parameter names."""
    CATEGORY = 'category'
    PAGE = 'page'
    LIMIT = 'limit'