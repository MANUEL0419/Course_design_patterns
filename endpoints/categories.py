from flask import request
from flask_restful import Resource, reqparse
from services.category_service import CategoryService
from utils.auth_utils import require_auth
from config.constants import HTTPStatus, Messages


class CategoriesResource(Resource):
    """Categories endpoint."""
    
    def __init__(self):
        self.category_service = CategoryService()
    
    @require_auth
    def get(self, category_id=None):
        """Get categories."""
        try:
            if category_id is not None:
                category = self.category_service.get_category_by_id(category_id)
                
                if not category:
                    return {
                        'message': Messages.CATEGORY_NOT_FOUND
                    }, HTTPStatus.NOT_FOUND
                
                return category.to_dict(), HTTPStatus.OK
            
            # Get all categories
            categories = self.category_service.get_all_categories()
            return [c.to_dict() for c in categories], HTTPStatus.OK
        
        except Exception as e:
            return {
                'message': f'Error retrieving categories: {str(e)}'
            }, HTTPStatus.INTERNAL_SERVER_ERROR
    
    @require_auth
    def post(self):
        """Create new category."""
        parser = reqparse.RequestParser()
        parser.add_argument('name', type=str, required=True, 
                          help='Name of the category is required')
        
        try:
            args = parser.parse_args()
            
            # Delegate to service
            category = self.category_service.create_category(name=args['name'])
            
            return {
                'message': Messages.CATEGORY_ADDED,
                'category': category.to_dict()
            }, HTTPStatus.CREATED
        
        except ValueError as e:
            return {
                'message': str(e)
            }, HTTPStatus.BAD_REQUEST
        
        except Exception as e:
            return {
                'message': f'Error creating category: {str(e)}'
            }, HTTPStatus.INTERNAL_SERVER_ERROR
    
    @require_auth
    def delete(self):
        """
        Delete category.
        
        MEJORA: Validación de reglas de negocio en el servicio
        """
        parser = reqparse.RequestParser()
        parser.add_argument('name', type=str, required=True, 
                          help='Name of the category is required')
        
        try:
            args = parser.parse_args()
            
            # Delegate to service (includes business rule validation)
            deleted = self.category_service.delete_category_by_name(args['name'])
            
            if deleted:
                return {
                    'message': Messages.CATEGORY_DELETED
                }, HTTPStatus.OK
            
            return {
                'message': Messages.CATEGORY_NOT_FOUND
            }, HTTPStatus.NOT_FOUND
        
        except ValueError as e:
            # Business rule violation (e.g., has products)
            return {
                'message': str(e)
            }, HTTPStatus.BAD_REQUEST
        
        except Exception as e:
            return {
                'message': f'Error deleting category: {str(e)}'
            }, HTTPStatus.INTERNAL_SERVER_ERROR
