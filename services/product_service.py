
from typing import List, Optional
from models.entities import Product
from repositories.product_repository import ProductRepository
from repositories.category_repository import CategoryRepository
from config.constants import Messages


class ProductService:
    """Service for product business logic."""
    
    def __init__(self):
        self.product_repo = ProductRepository()
        self.category_repo = CategoryRepository()
    
    def get_all_products(self) -> List[Product]:
        """
        Get all products.
        
        Returns:
            List[Product]: All products
        """
        return self.product_repo.get_all()
    
    def get_product_by_id(self, product_id: int) -> Optional[Product]:
        """
        Get product by ID.
        
        Args:
            product_id: Product ID
            
        Returns:
            Product or None
        """
        return self.product_repo.get_by_id(product_id)
    
    def get_products_by_category(self, category: str) -> List[Product]:
        """
        Get products filtered by category.
        
        Args:
            category: Category name
            
        Returns:
            List[Product]: Filtered products
        """
        return self.product_repo.get_by_category(category)
    
    def create_product(self, name: str, category: str, price: float) -> Product:
        """
        Create new product with validation.
        
        Args:
            name: Product name
            category: Category name
            price: Product price
            
        Returns:
            Product: Created product
            
        Raises:
            ValueError: If validation fails or category doesn't exist
        """
        # Validate category exists
        if not self.category_repo.get_by_name(category):
            raise ValueError(f"Category '{category}' does not exist")
        
        # Create and validate product
        product = Product(name=name, category=category, price=price)
        
        # Save to repository
        return self.product_repo.add(product)
    
    def update_product(self, product_id: int, name: Optional[str] = None,
                       category: Optional[str] = None, 
                       price: Optional[float] = None) -> Product:
        """
        Update existing product.
        
        Args:
            product_id: Product ID
            name: New name (optional)
            category: New category (optional)
            price: New price (optional)
            
        Returns:
            Product: Updated product
            
        Raises:
            ValueError: If product not found or validation fails
        """
        product = self.product_repo.get_by_id(product_id)
        
        if not product:
            raise ValueError(Messages.PRODUCT_NOT_FOUND)
        
        # Validate new category if provided
        if category and not self.category_repo.get_by_name(category):
            raise ValueError(f"Category '{category}' does not exist")
        
        # Update fields
        product.update(name=name, category=category, price=price)
        
        # Save changes
        return self.product_repo.update(product)
    
    def delete_product(self, product_id: int) -> bool:
        """
        Delete product.
        
        Args:
            product_id: Product ID
            
        Returns:
            bool: True if deleted, False if not found
        """
        return self.product_repo.delete(product_id)