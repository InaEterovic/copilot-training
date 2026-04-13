"""Data manager for business logic operations."""

from datetime import datetime
from typing import List

from .data_item import DataItem
from .data_repository import DataRepository
from .auth_service import AuthenticationService
from . import config


class DataManager:
    """Orchestrates business logic for data operations.
    
    Single Responsibility: Only responsible for data business logic.
    Open/Closed Principle: Can extend with new operations without modifying existing code.
    Dependency Inversion: Receives dependencies (DataRepository, AuthenticationService)
                          instead of creating them internally.
    """

    def __init__(
        self, repository: DataRepository, auth_service: AuthenticationService
    ):
        """Initialize with dependency injection.
        
        Args:
            repository: DataRepository instance for persistence
            auth_service: AuthenticationService instance for authentication
        """
        self.repository = repository
        self.auth_service = auth_service

    def add_item(self, value: str) -> DataItem:
        """Add a new item with current timestamp.
        
        Args:
            value: The value to store
            
        Returns:
            The created DataItem
        """
        items = self.repository.get_all()
        item_id = len(items) + 1
        timestamp = datetime.now().strftime(config.DATE_FORMAT)
        
        new_item = DataItem(id=item_id, value=value, timestamp=timestamp)
        self.repository.append(new_item)
        return new_item

    def list_items(self) -> List[DataItem]:
        """Retrieve all items from repository.
        
        Returns:
            List of all DataItem objects
        """
        return self.repository.get_all()

    def export_to_file(self) -> None:
        """Save current items to file.
        
        Returns:
            None
        """
        items = self.repository.get_all()
        self.repository.save(items)
