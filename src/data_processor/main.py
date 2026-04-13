"""Data processing application - main entry point.

This module orchestrates the application by initializing dependencies
and running the CLI interface.

SOLID Principles Applied:
- Single Responsibility: Each class has one reason to change
- Open/Closed: Can extend commands without modifying existing code
- Liskov Substitution: Repository interface is consistent
- Interface Segregation: Services have focused interfaces
- Dependency Inversion: All dependencies are injected, not created internally
"""

from .data_repository import DataRepository
from .auth_service import AuthenticationService
from .data_manager import DataManager
from .cli import CLI


def main() -> None:
    """Initialize application and run CLI."""
    # Phase 1: Initialize persistence layer
    repository = DataRepository()

    # Phase 2: Initialize authentication service
    auth_service = AuthenticationService()

    # Phase 3: Initialize business logic layer
    data_manager = DataManager(repository, auth_service)

    # Phase 4: Initialize presentation layer and run
    cli = CLI(data_manager)
    cli.run()


if __name__ == "__main__":
    main()
