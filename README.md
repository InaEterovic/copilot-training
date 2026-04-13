# Data Processing Application - SOLID Principles Refactoring

A clean, well-architected Python application demonstrating SOLID principles and modern code practices. This project showcases how to refactor monolithic, spaghetti code into a maintainable, testable, and scalable architecture.

## 📋 Overview

This application manages data items with authentication, persistence, and a command-line interface. The code has been completely refactored from a poorly-structured original implementation to follow all five SOLID principles.

## ✨ Key Improvements

### SOLID Principles Applied

- **Single Responsibility Principle (SRP)**: Each class has one reason to change
  - `DataRepository` → File I/O only
  - `AuthenticationService` → Credential validation only
  - `DataManager` → Business logic only
  - `CLI` → User interaction only

- **Open/Closed Principle (OCP)**: Open for extension, closed for modification
  - New commands can be added without modifying existing code

- **Liskov Substitution Principle (LSP)**: Interfaces are consistent and replaceable

- **Interface Segregation Principle (ISP)**: Classes have focused, minimal interfaces

- **Dependency Inversion Principle (DIP)**: Dependencies are injected, not created internally

### Code Quality Improvements

- ✅ **Eliminated global variables** (`l`, `d` → dependency injection)
- ✅ **Improved naming** (single-letter vars → meaningful names)
- ✅ **Removed dead code** (unused functions cleaned up)
- ✅ **JSON persistence** (human-readable, properly typed format)
- ✅ **Type hints** (all functions annotated)
- ✅ **Security** (credentials moved to `.env`)
- ✅ **Error handling** (input validation, graceful failures)
- ✅ **Documentation** (docstrings for all modules and functions)

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    CLI (Presentation)                   │
│              User input/output handling                 │
└───────────────────┬─────────────────────────────────────┘
                    │
        ┌───────────┴───────────┐
        │                       │
        ▼                       ▼
┌──────────────────┐    ┌──────────────────────┐
│  DataManager     │    │ AuthenticationService│
│ (Business Logic) │    │  (Validation)        │
└────────┬─────────┘    └──────────────────────┘
         │
    ┌────┴─────┐
    │           │
    ▼           ▼
┌────────────────────┐  ┌──────────────────┐
│ DataRepository     │  │  DataItem        │
│ (Persistence)      │  │  (Data Model)    │
└────────────────────┘  └──────────────────┘
```

## 📁 Project Structure

```
copilot-training/
├── src/
│   └── data_processor/              # Main application package
│       ├── __init__.py
│       ├── main.py                  # Entry point with dependency initialization
│       ├── cli.py                   # CLI interface (presentation layer)
│       ├── data_manager.py          # Business logic orchestrator
│       ├── data_repository.py       # JSON persistence layer
│       ├── auth_service.py          # Authentication service
│       ├── data_item.py             # Data model (dataclass)
│       └── config.py                # Configuration and constants
│
├── tests/                           # Unit tests
│   ├── __init__.py
│   ├── test_data_item.py
│   └── test_auth_service.py
│
├── docs/                            # Documentation
│   ├── ARCHITECTURE.md              # Detailed architecture overview
│   └── REFACTORING_PLAN.md          # Refactoring methodology
│
├── data/                            # Data directory (auto-created)
│   └── data.json                    # Persistent data storage
│
├── main.py                          # Root entry point (optional convenience script)
├── requirements.txt                 # Python dependencies
├── .env                             # Environment variables (git-ignored)
├── .env.example                     # Template for .env
├── .gitignore                       # Git exclusions
└── README.md                        # This file
```

## 🚀 Getting Started

### Prerequisites

- Python 3.10 or higher
- pip (Python package manager)

### Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/yourusername/copilot-training.git
   cd copilot-training
   ```

2. **Set up environment file** (optional)

   ```bash
   # Copy the template
   cp .env.example .env

   # Edit .env with your credentials (if different from defaults)
   ```

3. **Install dependencies** (optional - project mainly uses standard library)

   ```bash
   # Install testing and development tools
   pip install -r requirements.txt
   ```

4. **Run the application**

   ```bash
   # Using the main entry point
   python main.py

   # Or directly from the package
   python -m src.data_processor.main
   ```

## 💻 Usage

### Starting the Application

```
$ python process_data.py

=== User Authentication ===
Username: admin
Password: 12345

Welcome!

=== Data Management System ===
Commands: add | show | save | exit
```

### Available Commands

- **add** - Add a new data item with a timestamp
- **show** - Display all stored items in a formatted table
- **save** - Persist data to `data.json` file
- **exit** - Quit the application

### Example Session

```
What to do? (add/show/save/exit): add
Enter value: My first item

Added: My first item (ID: 1)

What to do? (add/show/save/exit): add
Enter value: My second item

Added: My second item (ID: 2)

What to do? (add/show/save/exit): show

======================================================================
ID    Value                          Timestamp
======================================================================
1     My first item                  2026-04-13 18:39:52
2     My second item                 2026-04-13 18:40:15
======================================================================

What to do? (add/show/save/exit): save
Data saved to file.

What to do? (add/show/save/exit): exit
Goodbye!
```

## 🔐 Authentication

Default credentials:

- **Username**: `admin`
- **Password**: `12345`

These can be customized by editing `.env`:

```
AUTH_USERNAME=admin
AUTH_PASSWORD=12345
```

## 📊 Data Storage

Data is stored in `data.json` in JSON format:

```json
[
  {
    "id": 1,
    "value": "My first item",
    "timestamp": "2026-04-13 18:39:52"
  },
  {
    "id": 2,
    "value": "My second item",
    "timestamp": "2026-04-13 18:40:15"
  }
]
```

## 🧪 Testing

To verify the application works correctly:

```bash
# Test successful authentication
python process_data.py << EOF
admin
12345
show
exit
EOF

# Test failed authentication
python process_data.py << EOF
wronguser
wrongpass
EOF

# Test data persistence across runs
python process_data.py << EOF
admin
12345
add
Test Item
save
exit
EOF

# Run again to verify data persists
python process_data.py << EOF
admin
12345
show
exit
EOF
```

## 🧪 Testing

Run the included unit tests:

```bash
# Run all tests
pytest tests/

# Run with verbosity
pytest tests/ -v

# Run with coverage report
pytest tests/ --cov=src
```

**Current Test Coverage:**

- `test_data_item.py` - DataItem dataclass tests
- `test_auth_service.py` - Authentication service tests

## 📖 Documentation

For detailed information, see:

- **[ARCHITECTURE.md](docs/ARCHITECTURE.md)** - Detailed architecture overview, layer explanations, and design decisions
- **[REFACTORING_PLAN.md](docs/REFACTORING_PLAN.md)** - Complete refactoring methodology and SOLID principles implementation

## 📚 Code Organization

### Module Responsibilities

**src/data_processor/main.py** - Entry point

- Initializes dependencies in correct order
- Sets up dependency injection
- Runs the CLI

**src/data_processor/cli.py** - User interface

- Handles user input/output
- Formats data for display
- No business logic

**src/data_processor/data_manager.py** - Business orchestrator

- Coordinates between repository and services
- Performs business operations
- Depends on repository and auth service

**src/data_processor/data_repository.py** - Persistence layer

- Loads/saves data to JSON
- Uses context managers for safe file I/O
- No business logic

**src/data_processor/auth_service.py** - Authentication

- Validates user credentials
- Single responsibility

**src/data_processor/data_item.py** - Data model

- Dataclass for type safety
- JSON serialization/deserialization

**src/data_processor/config.py** - Configuration

- Centralized settings
- Reads environment variables
- Defines file paths and constants

## 🔄 Dependency Injection Flow

```
main() [in main.py]
  ├── DataRepository()           [Persistence]
  ├── AuthenticationService()    [Authentication]
  │
  └── DataManager(repo, auth)    [Business Logic]
      │
      └── CLI(manager)           [Presentation]
          └── cli.run()
```

No dependencies are created inside classes—they're all injected. This makes the code:

- **Testable**: Easy to inject mock objects
- **Flexible**: Can swap implementations
- **Maintainable**: Clear dependencies
- **Loosely Coupled**: Classes don't know about each other's creation

## 📝 Original vs Refactored

### Before

```python
# Global variables (bad!)
l = []
d = {"u": "admin", "p": "12345"}

def fn(a, b):  # Cryptic function name
    global l
    # Does add, show, save all in one function
    # ...

def check(u, p):  # Insecure authentication
    if u == d["u"] and p == d["p"]:
        return True
```

**Issues:**

- Global variables hard to track
- One function does multiple things
- Poor naming makes code unclear
- Hardcoded credentials
- Direct file I/O without context managers
- Dead code mixed in

### After

```python
# Structured architecture
class DataRepository:
    """Handles persistence only"""
    def load(self) -> List[DataItem]: ...
    def save(self, items: List[DataItem]): ...

class AuthenticationService:
    """Handles authentication only"""
    def authenticate(self, username, password) -> bool: ...

class DataManager:
    """Orchestrates business logic"""
    def add_item(self, value: str) -> DataItem: ...
    def list_items(self) -> List[DataItem]: ...

class CLI:
    """Handles user interaction"""
    def run(self): ...
```

**Improvements:**

- No global variables
- Each class has one responsibility
- Clear, descriptive names
- Credentials in environment variables
- Context managers for file operations
- Clean separation of concerns

## 🎓 Learning Resources

This project demonstrates:

- **SOLID Principles** - How to write maintainable, scalable code
- **Design Patterns** - Dependency Injection
- **Clean Code** - Meaningful naming, focused functions
- **Type Hints** - Modern Python type annotations
- **Data Structures** - Dataclasses for type safety
- **File I/O** - Context managers and JSON handling
- **Architecture** - Layered architecture pattern

## 📖 Further Improvements

Potential enhancements for learning:

- Add unit tests with pytest
- Add logging module for debugging
- Implement persistent authentication
- Add data validation layer
- Create configuration file support
- Add command extensions for new operations

## 📄 License

This project is provided as-is for educational purposes.

## 👤 Author

Created as part of Copilot Training - demonstrating refactoring techniques and SOLID principles.

---

**Questions?** Refer to [Plan.md](Plan.md) for detailed refactoring documentation.
