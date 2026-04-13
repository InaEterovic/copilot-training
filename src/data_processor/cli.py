"""Command-line interface for user interaction."""

from .data_manager import DataManager
from .data_item import DataItem


class CLI:
    """Handles user interaction and presentation layer.
    
    Single Responsibility: Only responsible for user I/O and presentation.
    Dependency Inversion: Receives DataManager instead of creating it.
    """

    def __init__(self, data_manager: DataManager):
        """Initialize CLI with dependency injection.
        
        Args:
            data_manager: DataManager instance for business logic
        """
        self.data_manager = data_manager

    def authenticate_user(self) -> bool:
        """Prompt user for credentials and authenticate.
        
        Returns:
            True if authentication successful, False otherwise
        """
        print("\n=== User Authentication ===")
        username = input("Username: ").strip()
        password = input("Password: ").strip()

        if self.data_manager.auth_service.authenticate(username, password):
            print("Welcome!\n")
            return True
        else:
            print("Authentication failed. Invalid credentials.\n")
            return False

    def display_items(self, items: list[DataItem]) -> None:
        """Display all items in formatted table.
        
        Args:
            items: List of DataItem objects to display
        """
        if not items:
            print("\nNo items found.\n")
            return

        print("\n" + "=" * 70)
        print(f"{'ID':<5} {'Value':<30} {'Timestamp':<30}")
        print("=" * 70)
        
        for item in items:
            print(f"{item.id:<5} {item.value:<30} {item.timestamp:<30}")
        
        print("=" * 70 + "\n")

    def prompt_for_value(self) -> str:
        """Prompt user for a value to add.
        
        Returns:
            The value entered by user
        """
        return input("Enter value: ").strip()

    def run_command_loop(self) -> None:
        """Main command loop for user interaction."""
        print("\n=== Data Management System ===")
        print("Commands: add | show | save | exit\n")

        while True:
            command = input("What to do? (add/show/save/exit): ").strip().lower()

            if command == "exit":
                print("Goodbye!")
                break

            elif command == "add":
                value = self.prompt_for_value()
                if value:
                    item = self.data_manager.add_item(value)
                    print(f"Added: {item.value} (ID: {item.id})\n")
                else:
                    print("Value cannot be empty.\n")

            elif command == "show":
                items = self.data_manager.list_items()
                self.display_items(items)

            elif command == "save":
                self.data_manager.export_to_file()
                print("Data saved to file.\n")

            else:
                print("Unknown command. Please use: add | show | save | exit\n")

    def run(self) -> None:
        """Main entry point for CLI application."""
        if self.authenticate_user():
            self.run_command_loop()
