
from abc import ABC, abstractmethod
from typing import List, Optional, Dict, Any, TypeVar, Generic
import json
from config.settings import get_config
from config.constants import DatabaseKeys

T = TypeVar('T')

config = get_config()


class IRepository(ABC, Generic[T]):
    """
    Interface for repository pattern.
    Define los métodos que todo repositorio debe implementar.
    """
    
    @abstractmethod
    def get_all(self) -> List[T]:
        """Get all entities."""
        pass
    
    @abstractmethod
    def get_by_id(self, entity_id: int) -> Optional[T]:
        """Get entity by ID."""
        pass
    
    @abstractmethod
    def add(self, entity: T) -> T:
        """Add new entity."""
        pass
    
    @abstractmethod
    def update(self, entity: T) -> T:
        """Update existing entity."""
        pass
    
    @abstractmethod
    def delete(self, entity_id: int) -> bool:
        """Delete entity by ID."""
        pass


class JSONDatabase:
    """
    Singleton class to manage JSON database connection.
    
    MEJORA: Singleton Pattern asegura una sola instancia
    compartida por todos los repositorios.
    """
    _instance = None
    _data = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(JSONDatabase, cls).__new__(cls)
            cls._instance._load_data()
        return cls._instance
    
    def _load_data(self):
        """Load data from JSON file."""
        try:
            with open(config.DATABASE_PATH, 'r', encoding='utf-8') as file:
                self._data = json.load(file)
        except FileNotFoundError:
            self._data = {
                DatabaseKeys.PRODUCTS: [],
                DatabaseKeys.CATEGORIES: [],
                DatabaseKeys.FAVORITES: []
            }
            self._save_data()
        except json.JSONDecodeError as e:
            raise ValueError(f"Invalid JSON in database file: {e}")
    
    def _save_data(self):
        """Save data to JSON file."""
        try:
            with open(config.DATABASE_PATH, 'w', encoding='utf-8') as file:
                json.dump(self._data, file, indent=4, ensure_ascii=False)
        except Exception as e:
            raise IOError(f"Error saving database: {e}")
    
    def get_collection(self, collection_name: str) -> List[Dict]:
        """Get a collection from database."""
        return self._data.get(collection_name, [])
    
    def set_collection(self, collection_name: str, data: List[Dict]):
        """Set a collection in database and save."""
        self._data[collection_name] = data
        self._save_data()
    
    def reload(self):
        """Reload data from file."""
        self._load_data()
