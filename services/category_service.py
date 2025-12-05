
from typing import List, Optional
from models.entities import Category
from repositories.category_repository import CategoryRepository
from repositories.product_repository import ProductRepository
from config.constants import Messages


class CategoryService:
    """Service for category business logic."""
    
    def __init__(self):
        self.category_repo = CategoryRepository()
        self.product_repo = ProductRepository()
    
    def get_all_categories(self) -> List[Category]:
        """Get all categories."""
        return self.category_repo.get_all()
    
    def get_category_by_id(self, category_id: int) -> Optional[Category]:
        """Get category by ID."""
        return self.category_repo.get_by_id(category_id)
    
    def get_category_by_name(self, name: str) -> Optional[Category]:
        """Get category by name."""
        return self.category_repo.get_by_name(name)
    
    def create_category(self, name: str) -> Category:
        """
        Create new category.
        
        Args:
            name: Category name
            
        Returns:
            Category: Created category
            
        Raises:
            ValueError: If category already exists
        """
        category = Category(name=name)
        return self.category_repo.add(category)
    
    def delete_category(self, category_id: int) -> bool:
        """
        Delete category.
        
        BUSINESS RULE: Only delete if no products use this category.
        
        Args:
            category_id: Category ID
            
        Returns:
            bool: True if deleted
            
        Raises:
            ValueError: If category has products
        """
        category = self.category_repo.get_by_id(category_id)
        
        if not category:
            return False
        
        # Check if any products use this category
        products_in_category = self.product_repo.get_by_category(category.name)
        
        if products_in_category:
            raise ValueError(
                f"Cannot delete category '{category.name}'. "
                f"It has {len(products_in_category)} product(s) associated."
            )
        
        return self.category_repo.delete(category_id)
    
    def delete_category_by_name(self, name: str) -> bool:
        """
        Delete category by name.
        
        Args:
            name: Category name
            
        Returns:
            bool: True if deleted
            
        Raises:
            ValueError: If category has products
        """
        category = self.category_repo.get_by_name(name)
        
        if not category:
            return False
        
        return self.delete_category(category.id)
