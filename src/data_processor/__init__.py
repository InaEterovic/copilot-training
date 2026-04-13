"""Data Processor Application - A SOLID principles refactoring example.

This package demonstrates clean architecture with dependency injection,
separation of concerns, and adherence to SOLID principles.
"""

__version__ = "1.0.0"
__author__ = "Copilot Training"

from .data_item import DataItem
from .data_repository import DataRepository
from .auth_service import AuthenticationService
from .data_manager import DataManager
from .cli import CLI

__all__ = [
    "DataItem",
    "DataRepository",
    "AuthenticationService",
    "DataManager",
    "CLI",
]
