from typing import List, Optional
from config.settings import DatabaseKeys
from models.entities import Category
from repositories.base_repository import IRepository, JSONDatabase


class CategoryRepository(IRepository[Category]):
    """Repository for Category entities."""
    
    def __init__(self):
        self.db = JSONDatabase()
        self.collection_name = DatabaseKeys.CATEGORIES
    
    def get_all(self) -> List[Category]:
        """Get all categories."""
        categories_data = self.db.get_collection(self.collection_name)
        return [Category.from_dict(c) for c in categories_data]
    
    def get_by_id(self, category_id: int) -> Optional[Category]:
        """Get category by ID."""
        categories = self.get_all()
        return next((c for c in categories if c.id == category_id), None)
    
    def get_by_name(self, name: str) -> Optional[Category]:
        """Get category by name."""
        categories = self.get_all()
        return next((c for c in categories if c.name.lower() == name.lower()), None)
    
    def add(self, category: Category) -> Category:
        """Add new category."""
        # Check if already exists
        if self.get_by_name(category.name):
            raise ValueError(f"Category '{category.name}' already exists")
        
        categories_data = self.db.get_collection(self.collection_name)
        
        # Generate new ID
        if category.id is None:
            max_id = max([c.get('id', 0) for c in categories_data], default=0)
            category.id = max_id + 1
        
        categories_data.append(category.to_dict())
        self.db.set_collection(self.collection_name, categories_data)
        
        return category
    
    def update(self, category: Category) -> Category:
        """Update existing category."""
        categories_data = self.db.get_collection(self.collection_name)
        
        for i, c in enumerate(categories_data):
            if c.get('id') == category.id:
                categories_data[i] = category.to_dict()
                self.db.set_collection(self.collection_name, categories_data)
                return category
        
        raise ValueError(f"Category with ID {category.id} not found")
    
    def delete(self, category_id: int) -> bool:
        """Delete category by ID."""
        categories_data = self.db.get_collection(self.collection_name)
        original_length = len(categories_data)
        
        categories_data = [c for c in categories_data if c.get('id') != category_id]
        
        if len(categories_data) < original_length:
            self.db.set_collection(self.collection_name, categories_data)
            return True
        
        return False
    
    def delete_by_name(self, name: str) -> bool:
        """Delete category by name."""
        category = self.get_by_name(name)
        if category:
            return self.delete(category.id)
        return False
