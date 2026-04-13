"""Data item model."""

from dataclasses import dataclass, asdict
from typing import Dict, Any


@dataclass
class DataItem:
    """Represents a single data item with id, value, and timestamp."""

    id: int
    value: str
    timestamp: str

    def to_dict(self) -> Dict[str, Any]:
        """Convert DataItem to dictionary for JSON serialization."""
        return asdict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "DataItem":
        """Create DataItem from dictionary (JSON deserialization)."""
        return cls(id=data["id"], value=data["value"], timestamp=data["timestamp"])
