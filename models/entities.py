
from dataclasses import dataclass, asdict, field
from typing import Optional, Dict, Any
from datetime import datetime


@dataclass
class Product:
    """
    Product entity with validation.
    
    MEJORA: Usar dataclass reduce boilerplate code
    y proporciona métodos __init__, __repr__, __eq__ automáticamente
    """
    name: str
    category: str
    price: float
    id: Optional[int] = None
    created_at: Optional[str] = field(default_factory=lambda: datetime.now().isoformat())
    
    def __post_init__(self):
        """Validate data after initialization."""
        self.validate()
    
    def validate(self):
        """
        Validate product data.
        
        Raises:
            ValueError: If validation fails
        """
        if not self.name or not self.name.strip():
            raise ValueError("Product name cannot be empty")
        
        if not self.category or not self.category.strip():
            raise ValueError("Product category cannot be empty")
        
        if self.price < 0:
            raise ValueError("Product price cannot be negative")
        
        if self.id is not None and self.id < 1:
            raise ValueError("Product ID must be positive")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert product to dictionary for JSON serialization."""
        data = asdict(self)
        # Remove created_at if you don't want it in API responses
        # data.pop('created_at', None)
        return data
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Product':
        """
        Create Product from dictionary.
        
        Args:
            data: Dictionary with product data
            
        Returns:
            Product: New product instance
        """
        return cls(
            id=data.get('id'),
            name=data['name'],
            category=data['category'],
            price=data['price'],
            created_at=data.get('created_at')
        )
    
    def update(self, name: Optional[str] = None, 
               category: Optional[str] = None, 
               price: Optional[float] = None):
        """
        Update product fields.
        
        Args:
            name: New name (optional)
            category: New category (optional)
            price: New price (optional)
        """
        if name is not None:
            self.name = name
        if category is not None:
            self.category = category
        if price is not None:
            self.price = price
        
        self.validate()


@dataclass
class Category:
    """Category entity with validation."""
    name: str
    id: Optional[int] = None
    
    def __post_init__(self):
        """Validate data after initialization."""
        self.validate()
    
    def validate(self):
        """
        Validate category data.
        
        Raises:
            ValueError: If validation fails
        """
        if not self.name or not self.name.strip():
            raise ValueError("Category name cannot be empty")
        
        if self.id is not None and self.id < 1:
            raise ValueError("Category ID must be positive")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert category to dictionary."""
        return asdict(self)
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Category':
        """Create Category from dictionary."""
        return cls(
            id=data.get('id'),
            name=data['name']
        )


@dataclass
class Favorite:
    """Favorite entity representing a user's favorite product."""
    user_id: int
    product_id: int
    id: Optional[int] = None
    added_at: Optional[str] = field(default_factory=lambda: datetime.now().isoformat())
    
    def __post_init__(self):
        """Validate data after initialization."""
        self.validate()
    
    def validate(self):
        """
        Validate favorite data.
        
        Raises:
            ValueError: If validation fails
        """
        if self.user_id < 1:
            raise ValueError("User ID must be positive")
        
        if self.product_id < 1:
            raise ValueError("Product ID must be positive")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert favorite to dictionary."""
        return asdict(self)
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Favorite':
        """Create Favorite from dictionary."""
        return cls(
            id=data.get('id'),
            user_id=data['user_id'],
            product_id=data['product_id'],
            added_at=data.get('added_at')
        )