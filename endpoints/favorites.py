
from flask import request
from flask_restful import Resource, reqparse
from services.favorite_service import FavoriteService
from utils.auth_utils import require_auth
from config.constants import HTTPStatus, Messages


class FavoritesResource(Resource):
    """Favorites endpoint."""
    
    def __init__(self):
        self.favorite_service = FavoriteService()
    
    @require_auth
    def get(self):
        """
        Get all favorites.
        
        TODO: Filter by user_id from authenticated user
        """
        try:
            favorites = self.favorite_service.get_all_favorites()
            return [f.to_dict() for f in favorites], HTTPStatus.OK
        
        except Exception as e:
            return {
                'message': f'Error retrieving favorites: {str(e)}'
            }, HTTPStatus.INTERNAL_SERVER_ERROR
    
    @require_auth
    def post(self):
        """Add product to favorites."""
        parser = reqparse.RequestParser()
        parser.add_argument('user_id', type=int, required=True, 
                          help='User ID is required')
        parser.add_argument('product_id', type=int, required=True, 
                          help='Product ID is required')
        
        try:
            args = parser.parse_args()
            
            # Delegate to service (includes validation)
            favorite = self.favorite_service.add_to_favorites(
                user_id=args['user_id'],
                product_id=args['product_id']
            )
            
            return {
                'message': Messages.FAVORITE_ADDED,
                'favorite': favorite.to_dict()
            }, HTTPStatus.CREATED
        
        except ValueError as e:
            return {
                'message': str(e)
            }, HTTPStatus.BAD_REQUEST
        
        except Exception as e:
            return {
                'message': f'Error adding to favorites: {str(e)}'
            }, HTTPStatus.INTERNAL_SERVER_ERROR
    
    @require_auth
    def delete(self):
        """Remove product from favorites."""
        parser = reqparse.RequestParser()
        parser.add_argument('user_id', type=int, required=True, 
                          help='User ID is required')
        parser.add_argument('product_id', type=int, required=True, 
                          help='Product ID is required')
        
        try:
            args = parser.parse_args()
            
            # Delegate to service
            removed = self.favorite_service.remove_from_favorites(
                user_id=args['user_id'],
                product_id=args['product_id']
            )
            
            if removed:
                return {
                    'message': Messages.FAVORITE_REMOVED
                }, HTTPStatus.OK
            
            return {
                'message': 'Favorite not found'
            }, HTTPStatus.NOT_FOUND
        
        except Exception as e:
            return {
                'message': f'Error removing favorite: {str(e)}'
            }, HTTPStatus.INTERNAL_SERVER_ERROR