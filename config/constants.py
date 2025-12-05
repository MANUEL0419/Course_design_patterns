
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