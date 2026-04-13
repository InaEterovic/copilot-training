# Plan: Refactor process_data.py to SOLID Principles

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

### Phase 2: Business Logic Refactoring (_depends on Phase 1_)

4. **DataManager class** — orchestrates business operations
   - **Dependency injection**: receives `DataRepository` and `AuthenticationService` via constructor
   - Methods:
     - `add_item(value)` → creates DataItem with current timestamp
     - `list_items()` → returns all items
     - `export_to_file()` → persists to JSON
   - Single responsibility: data operations only

### Phase 3: CLI Layer Separation (_depends on Phase 2_)

5. **CLI class** — handles user interaction (presentation layer)
   - Dependency injection: receives `DataManager`
   - Methods:
     - `authenticate_user()` → loops until auth succeeds
     - `run_command_loop()` → main menu logic
     - `display_items()`, `prompt_for_value()`, etc. — I/O formatting
   - Decouples business logic from user input/output

### Phase 4: Configuration & Credentials (_parallel with Phases 2–3_)

6. **Create `.env` file** for sensitive data
   - Store `AUTH_USERNAME` and `AUTH_PASSWORD` as environment variables
   - Git-ignore `.env` file in production
   - Use `python-dotenv` library or `os.getenv()` for retrieval

7. **Create `config.py`** — centralization of settings
   - File paths, formats, constants

### Phase 5: Main Entry Point (_depends on Phases 3–4_)

8. **Refactor main execution flow**
   - Use `if __name__ == "__main__":` block
   - Initialize dependencies in proper order
   - Pass dependencies to CLI
   - Remove all global variable references

### Phase 6: Cleanup (_parallel with Phase 5_)

9. **Remove dead code** (`calculate_something_else()`)
10. **Rename single-letter variables** to meaningful names throughout
11. **Add docstrings and type hints**

## Relevant Files

- `process_data.py` — completely restructured with new classes
- `.env` — new file for credentials (must be git-ignored)
- `config.py` — new file for configuration constants
- `data.json` — new file format for persistence (replaces `data.txt`)

## Verification Steps

1. **Linting & Type Checking**
   - Run `pylint` and `mypy` with no errors/warnings

2. **Manual Testing**
   - Start program → authenticate with correct credentials ✓
   - Add items → verify they appear in list ✓
   - Save → verify `data.json` contains correct items ✓
   - Restart program → verify data persists ✓
   - Fail authentication → verify rejection ✓

3. **Code Review**
   - Verify no global variables remain: `grep "global " process_data.py` → 0 results
   - All single-letter variables renamed

4. **SOLID Compliance Check**
   - SRP: Each class has one reason to change ✓
   - OCP: Can extend commands without modifying existing code ✓
   - DIP: All classes receive dependencies, not create them ✓

## Decisions & Scope

- **Included**: Full refactor to SOLID, JSON persistence, environment-based credentials, type hints, dead code removal
- **Excluded**: External authentication systems, multi-user support, database migration, extensive error recovery
- **Credentials Strategy**: Environment variables via `python-dotenv` (simple, secure for local dev)
- **Data Format**: JSON (human-readable, widely supported, better than string representation)
- **Backward Compatibility**: No migration from `data.txt` (clean break)

## Further Considerations

1. **Testing Framework** — Should include pytest structure with tests for DataRepository and DataManager
2. **Logging** — Simple Python logging module for easier debugging
3. **Backward Compatibility** — Existing `data.txt` will not be automatically migrated
