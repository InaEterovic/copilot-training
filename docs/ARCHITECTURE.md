# Architecture Documentation

## Project Structure

```
copilot-training/
├── src/
│   └── data_processor/          # Main application package
│       ├── __init__.py
│       ├── main.py              # Entry point with dependency initialization
│       ├── cli.py               # Presentation layer - user I/O
│       ├── data_manager.py      # Business logic orchestrator
│       ├── data_repository.py   # Persistence layer - JSON storage
│       ├── auth_service.py      # Authentication service
│       ├── data_item.py         # Data model (dataclass)
│       └── config.py            # Configuration and constants
│
├── tests/                        # Unit tests
│   ├── __init__.py
│   ├── test_data_item.py
│   ├── test_auth_service.py
│   └── test_data_manager.py (planned)
│
├── docs/                         # Documentation
│   ├── ARCHITECTURE.md          # This file
│   ├── REFACTORING_PLAN.md      # Detailed refactoring plan
│   └── CONTRIBUTING.md          (optional)
│
├── data/                         # Data directory (auto-created)
│   └── data.json               # Persistent data storage
│
├── main.py                      # Root entry point (optional)
├── requirements.txt              # Python dependencies
├── .env.example                 # Environment variables template
├── .env                         # Environment variables (git-ignored)
├── .gitignore                   # Git exclusions
└── README.md                    # Project overview and usage guide
```

## Layer Architecture

### 1. **Presentation Layer** (CLI)

- **File**: `cli.py`
- **Responsibility**: User interaction and output formatting
- **Public Methods**:
  - `run()` - Main entry point
  - `authenticate_user()` - Prompts for credentials
  - `run_command_loop()` - Main user menu
  - `display_items(items)` - Formats and displays data
  - `prompt_for_value()` - Gets user input

### 2. **Business Logic Layer** (DataManager)

- **File**: `data_manager.py`
- **Responsibility**: Orchestrates operations and domain logic
- **Public Methods**:
  - `add_item(value)` - Creates and saves new item
  - `list_items()` - Retrieves all items
  - `export_to_file()` - Persists data

### 3. **Persistence Layer** (DataRepository)

- **File**: `data_repository.py`
- **Responsibility**: File I/O and data storage
- **Public Methods**:
  - `load()` - Reads from JSON
  - `save(items)` - Writes to JSON
  - `append(item)` - Adds single item
  - `get_all()` - Retrieves all items

### 4. **Services**

- **AuthenticationService** (`auth_service.py`)
  - Validates user credentials
  - Reads from environment or config

### 5. **Models**

- **DataItem** (`data_item.py`)
  - Dataclass for type safety
  - Handles serialization/deserialization

### 6. **Configuration**

- **config.py**
  - Centralized settings
  - Environment variable loading
  - File paths and constants

## Dependency Injection Flow

```
┌─────────────────────────────────────────────┐
│           main() function                   │
│   (Initializes and wires dependencies)      │
└──────────────────┬──────────────────────────┘
                   │
        ┌──────────┴──────────┐
        │                     │
        ▼                     ▼
┌──────────────────┐  ┌──────────────────────┐
│DataRepository()  │  │AuthenticationService()│
│(Persistence)     │  │(Authentication)      │
└────────┬─────────┘  └──────────┬───────────┘
         │                       │
         └───────────┬───────────┘
                     │
                     ▼
            ┌────────────────────┐
            │DataManager(...)    │
            │(Business Logic)    │
            └────────┬───────────┘
                     │
                     ▼
              ┌─────────────┐
              │CLI(manager) │
              │(Presentation)│
              └─────────────┘
```

### Why Dependency Injection?

1. **Testability** - Easy to inject mock objects
2. **Flexibility** - Can swap implementations
3. **Maintainability** - Clear dependencies
4. **Reusability** - Services usable in other contexts
5. **Decoupling** - Classes don't create their dependencies

## SOLID Principles Implementation

### Single Responsibility Principle (SRP)

Each class has ONE reason to change:

- `DataRepository` - Only if storage format changes
- `AuthenticationService` - Only if auth logic changes
- `DataManager` - Only if business rules change
- `CLI` - Only if user interface changes
- `DataItem` - Only if data structure changes

### Open/Closed Principle (OCP)

- Can add new data types without modifying existing code
- Can add new commands by extending CLI without changing existing commands
- Can add new persistence formats by creating new Repository classes

### Liskov Substitution Principle (LSP)

- Repository interface is consistent and replaceable
- Could swap JSON for SQLite without breaking code

### Interface Segregation Principle (ISP)

- Classes have minimal, focused interfaces
- CLI doesn't expose all business logic methods
- DataManager only exposes business operations

### Dependency Inversion Principle (DIP)

- High-level modules don't depend on low-level modules
- Both depend on abstractions (dataclass interfaces)
- Dependencies are injected, not hardcoded

## Data Flow

### Adding an Item

```
User Input (CLI)
    ↓
cli.prompt_for_value()
    ↓
cli.run_command_loop() → data_manager.add_item()
    ↓
data_manager creates DataItem with timestamp
    ↓
data_manager calls repository.append()
    ↓
repository.load() reads existing items
    ↓
repository.save() writes JSON file
    ↓
CLI displays confirmation
```

### Authentication

```
User Input (CLI)
    ↓
cli.authenticate_user() gets username/password
    ↓
data_manager.auth_service.authenticate()
    ↓
Compares with credentials from config/environment
    ↓
Returns True/False to CLI
    ↓
CLI either shows menu or exits
```

## Configuration

### Environment Variables

- `AUTH_USERNAME` - Username for authentication (default: "admin")
- `AUTH_PASSWORD` - Password for authentication (default: "12345")

### File Locations

- `data/data.json` - Data storage (auto-created in `data/` directory)
- `.env` - Environment variables (git-ignored)

## Testing Strategy

### Unit Tests Included

- `test_data_item.py` - Tests DataItem model
- `test_auth_service.py` - Tests authentication logic

### Test Coverage Opportunities

- `test_data_manager.py` - Business logic tests
- `test_data_repository.py` - Persistence tests (with mocking)
- Integration tests for full data flow

### Running Tests

```bash
pytest tests/
pytest tests/ -v              # Verbose
pytest tests/ --cov=src       # With coverage
```

## Extension Points

### Adding New Commands

1. Add method to `DataManager` class
2. Add handler to `CLI.run_command_loop()`
3. No changes needed to other classes

### Changing Data Storage Format

1. Create new `Repository` class (e.g., `SQLiteRepository`)
2. Implement same interface (`load()`, `save()`, `append()`, `get_all()`)
3. Swap in `main()` initialization

### Adding More Business Rules

1. Extend `DataManager` with new methods
2. Add corresponding CLI commands
3. Business logic isolated and testable

## Best Practices Applied

✅ **Dependency Injection** - Dependencies passed to constructors  
✅ **Single Responsibility** - Each class does one thing  
✅ **DRY Principle** - No repeated code  
✅ **Type Hints** - All functions annotated  
✅ **Context Managers** - Safe file operations  
✅ **Docstrings** - Comprehensive documentation  
✅ **Error Handling** - Graceful failure handling  
✅ **No Global Variables** - All state managed in classes  
✅ **Meaningful Naming** - Clear, descriptive names  
✅ **Configuration** - Settings centralized
