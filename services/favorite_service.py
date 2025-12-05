from typing import List, Optional
from models.entities import Favorite
from repositories.favorite_repository import FavoriteRepository
from repositories.product_repository import ProductRepository
from config.constants import Messages


class FavoriteService:
    """Service for favorite business logic."""
    
    def __init__(self):
        self.favorite_repo = FavoriteRepository()
        self.product_repo = ProductRepository()
    
    def get_all_favorites(self) -> List[Favorite]:
        """Get all favorites."""
        return self.favorite_repo.get_all()
    
    def get_user_favorites(self, user_id: int) -> List[Favorite]:
        """Get favorites for specific user."""
        return self.favorite_repo.get_by_user(user_id)
    
    def add_to_favorites(self, user_id: int, product_id: int) -> Favorite:
        """
        Add product to user's favorites.
        
        BUSINESS RULE: Validate product exists before adding.
        
        Args:
            user_id: User ID
            product_id: Product ID
            
        Returns:
            Favorite: Created favorite
            
        Raises:
            ValueError: If product doesn't exist
        """
        # Validate product exists
        product = self.product_repo.get_by_id(product_id)
        
        if not product:
            raise ValueError(Messages.PRODUCT_NOT_FOUND)
        
        # Create favorite
        favorite = Favorite(user_id=user_id, product_id=product_id)
        
        return self.favorite_repo.add(favorite)
    
    def remove_from_favorites(self, user_id: int, product_id: int) -> bool:
        """
        Remove product from user's favorites.
        
        Args:
            user_id: User ID
            product_id: Product ID
            
        Returns:
            bool: True if removed
        """
        return self.favorite_repo.delete_by_user_and_product(user_id, product_id)