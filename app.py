from flask import Flask, jsonify
from flask_restful import Api
from config.settings import get_config
from config.constants import HTTPStatus
import logging


def create_app(env=None):
 
    app = Flask(__name__)
    
    # Load configuration
    config = get_config(env)
    app.config.from_object(config)
    
    # Setup logging
    setup_logging(app, config)
    
    # Initialize API
    api = Api(app)
    
    # Register endpoints
    register_endpoints(api)
    
    # Register error handlers
    register_error_handlers(app)
    
    # Log startup
    app.logger.info(f"Application started in {env or 'development'} mode")
    
    return app


def setup_logging(app, config):
    """
    Configure application logging.
    
    MEJORA: Logging estructurado en lugar de print()
    """
    log_level = logging.DEBUG if config.DEBUG else logging.INFO
    
    logging.basicConfig(
        level=log_level,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.StreamHandler(),
            logging.FileHandler('app.log')
        ]
    )
    
    app.logger.setLevel(log_level)


def register_endpoints(api):
    """
    Register all API endpoints.
    
    MEJORA: Centraliza registro de rutas
    """
    from endpoints.auth import AuthenticationResource
    from endpoints.products import ProductsResource
    from endpoints.categories import CategoriesResource
    from endpoints.favorites import FavoritesResource
    
    # Authentication
    api.add_resource(AuthenticationResource, '/auth')
    
    # Products
    api.add_resource(
        ProductsResource, 
        '/products', 
        '/products/<int:product_id>'
    )
    
    # Categories
    api.add_resource(
        CategoriesResource, 
        '/categories', 
        '/categories/<int:category_id>'
    )
    
    # Favorites
    api.add_resource(FavoritesResource, '/favorites')


def register_error_handlers(app):
    """
    Register global error handlers.
    
    MEJORA: Manejo consistente de errores en toda la app
    """
    
    @app.errorhandler(404)
    def not_found(error):
        """Handle 404 errors."""
        return jsonify({
            'message': 'Resource not found',
            'error': str(error)
        }), HTTPStatus.NOT_FOUND
    
    @app.errorhandler(500)
    def internal_error(error):
        """Handle 500 errors."""
        app.logger.error(f'Internal error: {error}')
        return jsonify({
            'message': 'Internal server error',
            'error': str(error)
        }), HTTPStatus.INTERNAL_SERVER_ERROR
    
    @app.errorhandler(400)
    def bad_request(error):
        """Handle 400 errors."""
        return jsonify({
            'message': 'Bad request',
            'error': str(error)
        }), HTTPStatus.BAD_REQUEST
    
    @app.errorhandler(Exception)
    def handle_exception(error):
        """Handle all uncaught exceptions."""
        app.logger.exception('Unhandled exception occurred')
        return jsonify({
            'message': 'An unexpected error occurred',
            'error': str(error)
        }), HTTPStatus.INTERNAL_SERVER_ERROR


# Create application instance
app = create_app()


if __name__ == '__main__':
    """
    Run the application.
    
    MEJORA: Usa configuración en lugar de valores hardcoded
    """
    config = get_config()
    app.run(
        host=config.HOST,
        port=config.PORT,
        debug=config.DEBUG
    )
