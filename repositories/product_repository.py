from config.settings import DatabaseKeys
from models.entities import Product
from typing import List, Optional

from repositories.base_repository import IRepository, JSONDatabase


class ProductRepository(IRepository[Product]):
    """Repository for Product entities."""
    
    def __init__(self):
        self.db = JSONDatabase()
        self.collection_name = DatabaseKeys.PRODUCTS
    
    def get_all(self) -> List[Product]:
        """Get all products."""
        products_data = self.db.get_collection(self.collection_name)
        return [Product.from_dict(p) for p in products_data]
    
    def get_by_id(self, product_id: int) -> Optional[Product]:
        """Get product by ID."""
        products = self.get_all()
        return next((p for p in products if p.id == product_id), None)
    
    def get_by_category(self, category: str) -> List[Product]:
        """Get products filtered by category."""
        products = self.get_all()
        return [p for p in products if p.category.lower() == category.lower()]
    
    def add(self, product: Product) -> Product:
        """Add new product."""
        products_data = self.db.get_collection(self.collection_name)
        
        # Generate new ID
        if product.id is None:
            max_id = max([p.get('id', 0) for p in products_data], default=0)
            product.id = max_id + 1
        
        products_data.append(product.to_dict())
        self.db.set_collection(self.collection_name, products_data)
        
        return product
    
    def update(self, product: Product) -> Product:
        """Update existing product."""
        products_data = self.db.get_collection(self.collection_name)
        
        for i, p in enumerate(products_data):
            if p.get('id') == product.id:
                products_data[i] = product.to_dict()
                self.db.set_collection(self.collection_name, products_data)
                return product
        
        raise ValueError(f"Product with ID {product.id} not found")
    
    def delete(self, product_id: int) -> bool:
        """Delete product by ID."""
        products_data = self.db.get_collection(self.collection_name)
        original_length = len(products_data)
        
        products_data = [p for p in products_data if p.get('id') != product_id]
        
        if len(products_data) < original_length:
            self.db.set_collection(self.collection_name, products_data)
            return True
        
        return False
    
    def exists(self, product_id: int) -> bool:
        """Check if product exists."""
        return self.get_by_id(product_id) is not None