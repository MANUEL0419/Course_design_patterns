
from flask import request
from flask_restful import Resource, reqparse
from services.product_service import ProductService
from utils.auth_utils import require_auth
from config.constants import HTTPStatus, Messages, QueryParams


class ProductsResource(Resource):
    """Products endpoint."""
    
    def __init__(self):
        self.product_service = ProductService()
    
    @require_auth
    def get(self, product_id=None):
        """
        Get products.
        
        MEJORA: Código limpio, fácil de leer
        - Sin validación de token duplicada (decorador)
        - Sin acceso directo a datos (servicio)
        - Manejo de errores centralizado
        """
        try:
            # Get single product
            if product_id is not None:
                product = self.product_service.get_product_by_id(product_id)
                
                if not product:
                    return {
                        'message': Messages.PRODUCT_NOT_FOUND
                    }, HTTPStatus.NOT_FOUND
                
                return product.to_dict(), HTTPStatus.OK
            
            # Get filtered by category
            category_filter = request.args.get(QueryParams.CATEGORY)
            
            if category_filter:
                products = self.product_service.get_products_by_category(category_filter)
            else:
                products = self.product_service.get_all_products()
            
            return [p.to_dict() for p in products], HTTPStatus.OK
        
        except Exception as e:
            return {
                'message': f'Error retrieving products: {str(e)}'
            }, HTTPStatus.INTERNAL_SERVER_ERROR
    
    @require_auth
    def post(self):
        """
        Create new product.
        
        MEJORA: Validación y creación delegadas al servicio
        """
        parser = reqparse.RequestParser()
        parser.add_argument('name', type=str, required=True, 
                          help='Name of the product is required')
        parser.add_argument('category', type=str, required=True, 
                          help='Category of the product is required')
        parser.add_argument('price', type=float, required=True, 
                          help='Price of the product is required')
        
        try:
            args = parser.parse_args()
            
            # Delegate to service
            product = self.product_service.create_product(
                name=args['name'],
                category=args['category'],
                price=args['price']
            )
            
            return {
                'message': Messages.PRODUCT_ADDED,
                'product': product.to_dict()
            }, HTTPStatus.CREATED
        
        except ValueError as e:
            return {
                'message': str(e)
            }, HTTPStatus.BAD_REQUEST
        
        except Exception as e:
            return {
                'message': f'Error creating product: {str(e)}'
            }, HTTPStatus.INTERNAL_SERVER_ERROR