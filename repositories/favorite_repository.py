
from typing import List, Optional
from config.settings import DatabaseKeys
from models.entities import Favorite
from repositories.base_repository import IRepository, JSONDatabase


class FavoriteRepository(IRepository[Favorite]):
    """Repository for Favorite entities."""
    
    def __init__(self):
        self.db = JSONDatabase()
        self.collection_name = DatabaseKeys.FAVORITES
    
    def get_all(self) -> List[Favorite]:
        """Get all favorites."""
        favorites_data = self.db.get_collection(self.collection_name)
        return [Favorite.from_dict(f) for f in favorites_data]
    
    def get_by_id(self, favorite_id: int) -> Optional[Favorite]:
        """Get favorite by ID."""
        favorites = self.get_all()
        return next((f for f in favorites if f.id == favorite_id), None)
    
    def get_by_user(self, user_id: int) -> List[Favorite]:
        """Get all favorites for a user."""
        favorites = self.get_all()
        return [f for f in favorites if f.user_id == user_id]
    
    def add(self, favorite: Favorite) -> Favorite:
        """Add new favorite."""
        # Check if already exists
        existing = next(
            (f for f in self.get_all() 
             if f.user_id == favorite.user_id and f.product_id == favorite.product_id),
            None
        )
        
        if existing:
            return existing  # Already in favorites
        
        favorites_data = self.db.get_collection(self.collection_name)
        
        # Generate new ID
        if favorite.id is None:
            max_id = max([f.get('id', 0) for f in favorites_data], default=0)
            favorite.id = max_id + 1
        
        favorites_data.append(favorite.to_dict())
        self.db.set_collection(self.collection_name, favorites_data)
        
        return favorite
    
    def update(self, favorite: Favorite) -> Favorite:
        """Update existing favorite."""
        favorites_data = self.db.get_collection(self.collection_name)
        
        for i, f in enumerate(favorites_data):
            if f.get('id') == favorite.id:
                favorites_data[i] = favorite.to_dict()
                self.db.set_collection(self.collection_name, favorites_data)
                return favorite
        
        raise ValueError(f"Favorite with ID {favorite.id} not found")
    
    def delete(self, favorite_id: int) -> bool:
        """Delete favorite by ID."""
        favorites_data = self.db.get_collection(self.collection_name)
        original_length = len(favorites_data)
        
        favorites_data = [f for f in favorites_data if f.get('id') != favorite_id]
        
        if len(favorites_data) < original_length:
            self.db.set_collection(self.collection_name, favorites_data)
            return True
        
        return False
    
    def delete_by_user_and_product(self, user_id: int, product_id: int) -> bool:
        """Delete favorite by user and product."""
        favorites_data = self.db.get_collection(self.collection_name)
        original_length = len(favorites_data)
        
        favorites_data = [
            f for f in favorites_data 
            if not (f.get('user_id') == user_id and f.get('product_id') == product_id)
        ]
        
        if len(favorites_data) < original_length:
            self.db.set_collection(self.collection_name, favorites_data)
            return True
        
        return False