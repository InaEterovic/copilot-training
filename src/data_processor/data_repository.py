"""Data repository for handling persistence operations."""

import json
from pathlib import Path
from typing import List

from .data_item import DataItem
from . import config


class DataRepository:
    """Handles JSON file persistence for data items.
    
    Single Responsibility: Only responsible for data storage and retrieval.
    """

    def __init__(self, file_path: Path = None):
        """Initialize repository with optional custom file path."""
        self.file_path = file_path or config.DATA_FILE
        self._ensure_file_exists()

    def _ensure_file_exists(self) -> None:
        """Create data file if it doesn't exist."""
        if not self.file_path.exists():
            self.file_path.parent.mkdir(parents=True, exist_ok=True)
            self.file_path.write_text(json.dumps([], indent=2))

    def load(self) -> List[DataItem]:
        """Load all items from JSON file.
        
        Returns:
            List of DataItem objects
        """
        try:
            with open(self.file_path, "r", encoding="utf-8") as f:
                data = json.load(f)
                return [DataItem.from_dict(item) for item in data]
        except (json.JSONDecodeError, FileNotFoundError):
            return []

    def save(self, items: List[DataItem]) -> None:
        """Save items to JSON file using context manager.
        
        Args:
            items: List of DataItem objects to save
        """
        self.file_path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.file_path, "w", encoding="utf-8") as f:
            data = [item.to_dict() for item in items]
            json.dump(data, f, indent=2)

    def append(self, item: DataItem) -> None:
        """Append a single item to the file.
        
        Args:
            item: DataItem to append
        """
        items = self.load()
        items.append(item)
        self.save(items)

    def get_all(self) -> List[DataItem]:
        """Retrieve all items from repository.
        
        Returns:
            List of all DataItem objects
        """
        return self.load()
