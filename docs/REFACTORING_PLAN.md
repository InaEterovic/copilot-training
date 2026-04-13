# Refactoring Plan: SOLID Principles Implementation

## TL;DR

Restructure the monolithic script into a layered architecture with separate classes:

- **DataRepository** — handles JSON file persistence
- **AuthenticationService** — manages user authentication
- **DataItem** — encapsulates data structure
- **DataManager** — orchestrates business logic
- **CLI** — handles user interaction

Remove all global variables through dependency injection, use JSON persistence with context managers, move credentials to environment variables, and eliminate dead code.

## Current Issues (SOLID Violations)

- **Single Responsibility**: `fn()` does add/show/save logic (violates SRP)
- **Open/Closed**: Hardcoded operations with if/elif chains (not extensible)
- **Dependency Inversion**: Direct file I/O and global variable dependencies
- **Global Variables**: `l` (data list) and `d` (credentials dict)
- **Poor Naming**: `l`, `d`, `fn`, `u`, `p`, `v`, `i` (meaningless names)
- **Security**: Hardcoded credentials in source code
- **No Data Validation**: Accepts any input without checks
- **Dead Code**: `calculate_something_else()` unused

## Implementation Phases

### Phase 1: Architecture Design (Foundation Classes)

1. **DataRepository class** — responsible for JSON file persistence
   - Methods: `load()`, `save(items)`, `append(item)`, `get_all()`
   - Uses context managers for file operations
   - Handles JSON serialization/deserialization

2. **AuthenticationService class** — handles user validation
   - Methods: `authenticate(username, password)` → bool
   - Reads credentials from environment variables or config file

3. **DataItem class** — encapsulates data structure (dataclass)
   - Fields: `id`, `value`, `timestamp`
   - Provides consistent typing

### Phase 2: Business Logic Refactoring

4. **DataManager class** — orchestrates business operations
   - **Dependency injection**: receives `DataRepository` and `AuthenticationService` via constructor
   - Methods:
     - `add_item(value)` → creates DataItem with current timestamp
     - `list_items()` → returns all items
     - `export_to_file()` → persists to JSON
   - Single responsibility: data operations only

### Phase 3: CLI Layer Separation

5. **CLI class** — handles user interaction (presentation layer)
   - Dependency injection: receives `DataManager`
   - Methods:
     - `authenticate_user()` → loops until auth succeeds
     - `run_command_loop()` → main menu logic
     - `display_items()`, `prompt_for_value()`, etc. — I/O formatting
   - Decouples business logic from user input/output

### Phase 4: Configuration & Credentials

6. **Create `.env` file** for sensitive data
   - Store `AUTH_USERNAME` and `AUTH_PASSWORD` as environment variables
   - Git-ignore `.env` file in production

7. **Create `config.py`** — centralization of settings
   - File paths, formats, constants

### Phase 5: Main Entry Point

8. **Refactor main execution flow**
   - Use `if __name__ == "__main__":` block
   - Initialize dependencies in proper order
   - Pass dependencies to CLI
   - Remove all global variable references

### Phase 6: Cleanup

9. **Remove dead code** (`calculate_something_else()`)
10. **Rename single-letter variables** to meaningful names throughout
11. **Add docstrings and type hints**

## Key Improvements

### SOLID Principles

- ✅ **SRP**: Each class has single responsibility
- ✅ **OCP**: Open for extension, closed for modification
- ✅ **LSP**: Consistent interfaces
- ✅ **ISP**: Focused interfaces
- ✅ **DIP**: Dependencies injected, not created internally

### Code Quality

- ✅ No global variables - dependency injection used throughout
- ✅ Meaningful naming - all single-letter variables replaced
- ✅ Dead code removed - unused functions eliminated
- ✅ Type hints - all methods annotated
- ✅ Context managers - safe file I/O operations
- ✅ Documentation - comprehensive docstrings

## Verification Results

✓ **Syntax**: All modules compile without errors  
✓ **Authentication**: Accepts correct credentials, rejects invalid  
✓ **Data Operations**: Add, list, and save all function correctly  
✓ **Persistence**: Data persists across program restarts  
✓ **Code Quality**: Zero global variables, meaningful naming

## Files Structure

```
src/data_processor/
├── __init__.py
├── main.py           (entry point)
├── cli.py            (presentation layer)
├── data_manager.py   (business logic)
├── data_repository.py (persistence)
├── auth_service.py   (authentication)
├── data_item.py      (data model)
└── config.py         (configuration)

tests/
├── test_data_item.py
├── test_auth_service.py
└── ... (more tests)

docs/
├── ARCHITECTURE.md
├── REFACTORING_PLAN.md
└── ... (more documentation)
```
