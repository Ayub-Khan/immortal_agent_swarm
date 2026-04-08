---
name: explore-codebase
description: |
  Fast codebase exploration and navigation for understanding project structure, 
  architecture, and dependencies. Use when: (1) Exploring unfamiliar codebases, 
  (2) Finding specific code patterns or definitions, (3) Understanding module 
  relationships, (4) Analyzing call graphs and dependencies, (5) Locating configuration 
  files, (6) Mapping project architecture.
---


# Explore Codebase

Fast, systematic codebase exploration for understanding architecture, finding code patterns, and analyzing dependencies.

## Overview

This skill provides efficient techniques for navigating and understanding codebases of any size. It focuses on using available tools (grep, find, glob) strategically to minimize exploration time while maximizing understanding.

## Quick Start

### Basic Exploration Flow

```
1. Map project structure → ls, tree, glob patterns
2. Find entry points → main files, configs, package.json
3. Identify key modules → grep imports, directory patterns
4. Trace specific flows → grep function calls, definitions
5. Document findings → architecture notes, call graphs
```

### Common Patterns

1. **Find File by Name**
   ```bash
   # Fast file lookup
   find . -name "*config*" -type f
   glob "**/config.*"
   ```

2. **Find Definition**
   ```bash
   # Find function/class definitions
   grep "^def\|^class\|^function\|^export" --type py
   grep -n "class UserService" .
   ```

3. **Find Usage/References**
   ```bash
   # Find all usages of a symbol
   grep "UserService" . --type py
   grep -n "import.*UserService" .
   ```

## Exploration Strategies

### Strategy 1: Top-Down (Architecture First)

Use when: Understanding overall system design, onboarding to new projects

```
Step 1: Identify project type and conventions
  - Check for: package.json, Cargo.toml, requirements.txt, go.mod
  - Look at: README, CONTRIBUTING, docs/

Step 2: Map directory structure
  - Top-level organization
  - Module boundaries
  - Test structure

Step 3: Find entry points
  - Main application files
  - CLI entry points
  - API endpoints
  - Migration scripts

Step 4: Identify core modules
  - Domain directories
  - Shared utilities
  - External integrations
```

### Strategy 2: Bottom-Up (Code Search First)

Use when: Debugging, finding specific implementations, tracing bugs

```
Step 1: Search for the target
  - Function name, class name, or error message
  - Configuration values, magic strings
  - API endpoints, route definitions

Step 2: Trace dependencies
  - Where is this called from?
  - What does it depend on?
  - What are the side effects?

Step 3: Build context
  - Read related files
  - Check tests for usage examples
  - Review commit history if available
```

### Strategy 3: Dependency Graph

Use when: Understanding module relationships, refactoring planning

```
Step 1: Map imports/exports per module
  grep "^import\|^from\|^require\|^export" --type py,js,ts

Step 2: Build dependency matrix
  - Which modules import which?
  - Circular dependencies?
  - Unused modules?

Step 3: Visualize relationships
  - Text-based tree output
  - Mermaid diagram
  - Dependency graph
```

## Fast Navigation Commands

### File Discovery

| Goal | Command | Alternative |
|------|---------|-------------|
| List all files | `find . -type f` | `glob "**/*"` |
| Find by extension | `glob "**/*.py"` | `find . -name "*.py"` |
| Find by pattern | `glob "**/test_*.py"` | `find . -name "*test*"` |
| Recent files | `ls -lt` | `find . -mtime -1` |
| Large files | `find . -size +100k` | - |

### Content Search

| Goal | Command | Tips |
|------|---------|------|
| Find in files | `grep "pattern" .` | Use --type for language filter |
| Find definition | `grep "^def\|^class"` | Language-specific patterns |
| Find TODOs | `grep "TODO\|FIXME\|XXX"` | Add -i for case-insensitive |
| Find imports | `grep "^import\|from.*import"` | Helps trace dependencies |
| Find strings | `grep '"message"'` | Search for UI text, error messages |

### Call Graph Analysis

**Find Callers of a Function:**
```bash
# Find all call sites for function 'process_user'
grep "process_user(" . --type py

# Exclude definition, show only calls
grep "process_user(" . --type py | grep -v "^def"
```

**Find Callees from a Function:**
```bash
# Read function body, then search for calls within it
ReadFile: path → function file
# Then grep for function calls in that scope
```

**Build Call Chain:**
```
Level 0: Entry point (main, handler)
  ↓ grep "entry_point("
Level 1: Direct callers
  ↓ Read each caller, grep their calls
Level 2: Secondary callers
  ↓ Continue until depth limit or no new functions
```

## Understanding Architecture

### Project Structure Patterns

**Layered Architecture:**
```
project/
├── api/           # Presentation layer
├── services/      # Business logic
├── repositories/  # Data access
├── models/        # Domain models
└── utils/         # Shared utilities
```

**Feature-Based Architecture:**
```
project/
├── users/
│   ├── api.py
│   ├── service.py
│   └── models.py
├── orders/
│   ├── api.py
│   ├── service.py
│   └── models.py
```

**Clean Architecture:**
```
project/
├── domain/        # Entities, value objects
├── usecases/      # Business rules
├── interface/     # Controllers, presenters
└── infrastructure/# DB, external services
```

### Identifying Conventions

1. **Naming Conventions**
   - Check existing files: snake_case vs camelCase
   - Test naming: test_*.py vs *_test.go
   - Class naming patterns

2. **Code Organization**
   - One class per file vs multiple exports
   - Flat vs nested directory structures
   - Public vs private naming (_prefix)

3. **Dependency Injection**
   - Constructor injection patterns
   - Service locator usage
   - Framework-specific (Spring, FastAPI, etc.)

## Templates

### Architecture Notes Template

```markdown
## Project: {name}

### Type
{language/framework}

### Structure
- Entry: {main file}
- Modules: {list}
- Tests: {location pattern}

### Key Dependencies
- {dependency}: {purpose}

### Data Flow
1. {step 1}
2. {step 2}
3. {step 3}

### Patterns Used
- {pattern}: {where used}

### Conventions
- Naming: {convention}
- Testing: {framework/location}
```

### Call Graph Template

```markdown
## Call Graph: {function_name}

### Entry Points
- {caller 1} ({file}:{line})
- {caller 2} ({file}:{line})

### Direct Dependencies
- {dep 1}: {purpose}
- {dep 2}: {purpose}

### Call Tree
```
{function_name}()
├── {child_1}()
│   └── {grandchild_1}()
├── {child_2}()
└── {child_3}()
```

### Side Effects
- {database write}
- {external API call}
- {file I/O}
```

### Mermaid Diagram

```mermaid
graph TD
    A[Entry Point] --> B[Service Layer]
    B --> C[Repository]
    C --> D[(Database)]
    B --> E[External API]
```

## Best Practices

1. **Start broad, then narrow** - Get the big picture before diving deep
2. **Follow the imports** - Import statements reveal dependencies
3. **Read tests** - Tests show how code is used
4. **Check types** - Type signatures document interfaces
5. **Use configuration** - Config files reveal environment requirements
6. **Cache findings** - Document discoveries to avoid re-exploration
7. **Verify assumptions** - Cross-check with multiple sources
8. **Respect conventions** - Follow existing patterns in the codebase

## Language-Specific Patterns

### Python
- Definitions: `^def`, `^class`, `^async def`
- Imports: `^import`, `^from`
- Decorators: `@`
- Type hints: `-> Type`, `: Type`

### JavaScript/TypeScript
- Exports: `^export`, `module.exports`
- Imports: `^import`, `^require`
- Functions: `^function`, `const.*=.*=>`, `async`
- Classes: `^class`

### Go
- Functions: `^func`
- Types: `^type`
- Packages: `^package`
- Imports: `^import`

### Rust
- Functions: `^fn`
- Structs: `^struct`, `^enum`
- Traits: `^trait`, `^impl`
- Modules: `^mod`, `^use`

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Too many results | Add file type filter, use more specific pattern |
| Can't find definition | Try different naming patterns (get_user vs getUser) |
| Circular imports | Build dependency graph, identify cycles |
| Hidden files | Check .dotfiles, vendor/, node_modules/ |
| Large files | Use head/tail, search specific line ranges |

---

*Last updated: 2026-04-09*
