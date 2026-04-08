---
name: serena-symbolic-tools
description: |
  Use Serena's native symbolic code tools for exploration, navigation, and editing.
  Replace file-grepping and bulk-reading with precise symbol-level operations.
  
  Use when: (1) Exploring any codebase file or module, (2) Finding definitions or
  references, (3) Editing functions/classes precisely, (4) Any task where you'd
  normally grep, glob, or read entire files.
---

# Serena Symbolic Tools

You have **native access to Serena's semantic code tools**. Use them as your primary way to explore and edit code. **Do not read complete files or use grep unless symbolic tools are insufficient or the situation is urgent.**

## Core Principle: Symbol-First, File-Last

**NEVER read a complete file unless you absolutely need full context or the situation is urgent/critical.**

Instead, use Serena's symbolic tools to extract exactly what you need:

| Need | Use This | Not This |
|------|----------|----------|
| See a file's structure | `get_symbols_overview` | `ReadFile` / `cat` |
| Find a class/function | `find_symbol` | `grep` / `Glob` |
| See who calls a method | `find_referencing_symbols` | `grep` |
| Read a specific method | `find_symbol` (include_body=true) | `ReadFile` |
| Edit a function/class | `replace_symbol_body` | string replacement |
| Add code after a symbol | `insert_after_symbol` | manual line counting |
| Add imports at top | `insert_before_symbol` | manual line counting |

Only use `ReadFile` or `cat` when:
1. You need **complete** context (e.g., understanding a complex 500-line module holistically)
2. The situation is **urgent/critical** and symbolic lookup would take too many steps
3. Serena tools fail or return empty results
4. You're reading config files, documentation, or non-code files

## Active Project

The Serena project `immortal_agent_swarm` is already active. You do NOT need to call `activate_project` unless working on a different project.

## Discovery Tools (Read-Only)

### 1. get_symbols_overview — Survey any file's structure

Use this **before touching any file**. It gives you a structured outline of all classes, functions, methods, and variables.

```
Tool: get_symbols_overview
Parameters:
  relative_path: "[backend-dir]/apps/users/views.py"
  depth: 1                    # optional: 0=top-level only, 1=immediate children
  max_answer_chars: -1        # optional: limit output size
```

**When to use:**
- First look at any file you need to modify
- Understanding a module's public API
- Planning where to insert new code

### 2. find_symbol — Locate classes, functions, methods by name

Use this **instead of grep** when searching for named code entities.

```
# Exact match
Tool: find_symbol
Parameters:
  name_path_pattern: "UserViewSet"
  include_body: true          # optional: include full source
  include_info: true          # optional: include docstring/signature

# Pattern match (substring)
Tool: find_symbol
Parameters:
  name_path_pattern: "UserViewSet"
  substring_matching: true
  include_body: true

# Restrict to a directory
Tool: find_symbol
Parameters:
  name_path_pattern: "UserViewSet"
  relative_path: "[backend-dir]/apps"
  include_body: true
```

**When to use:**
- Finding a class or function definition
- Reading a specific method's body without the surrounding file
- Checking a symbol's signature and docstring

**Key parameters:**
- `name_path_pattern`: Symbol name or path (e.g., `MyClass/my_method`)
- `include_body`: Include the full source code
- `include_info`: Include hover-like info (docstring, signature)
- `substring_matching`: Match partial names
- `relative_path`: Restrict search to a file or directory
- `depth`: Retrieve children (e.g., methods of a class)

### 3. find_referencing_symbols — Find all usages/callers

Use this **instead of grep** when tracing how a symbol is used across the codebase.

```
Tool: find_referencing_symbols
Parameters:
  name_path: "UserViewSet"
  relative_path: "[backend-dir]/apps/users/views.py"
```

**When to use:**
- Before renaming or refactoring — find all callers
- Tracing data flow from a function to its consumers
- Understanding the impact of a change

### 4. search_for_pattern — Regex search across code

Use this for non-symbol content (strings, TODOs, configuration values).

```
# Search in Python files
Tool: search_for_pattern
Parameters:
  pattern: "TODO.*refactor"
  type: "py"

# Search in TypeScript files
Tool: search_for_pattern
Parameters:
  pattern: "useEffect.*dispatch"
  glob: "**/*.{ts,tsx}"
```

**When to use:**
- Finding TODOs, FIXMEs, or specific string patterns
- Locating configuration values
- Searching for non-symbol content

## Editing Tools (Write)

### 5. replace_symbol_body — Precise symbol replacement

Use this **instead of string replacement** when editing a function, method, or class.

```
Tool: replace_symbol_body
Parameters:
  name_path: "UserViewSet/list"
  relative_path: "[backend-dir]/apps/users/views.py"
  body: |
    def list(self, request):
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)
```

**Important:** The `body` parameter includes the **entire symbol definition** including its signature line.

### 6. insert_after_symbol — Add code after a symbol

Use this to append code at the end of a file or after a specific symbol.

```
Tool: insert_after_symbol
Parameters:
  name_path: "UserViewSet"
  relative_path: "[backend-dir]/apps/users/views.py"
  body: |
    def new_method(self):
        pass
```

### 7. insert_before_symbol — Add code before a symbol

Use this to insert imports at the top of a file or before a specific symbol.

```
Tool: insert_before_symbol
Parameters:
  name_path: "UserViewSet"
  relative_path: "[backend-dir]/apps/users/views.py"
  body: "import logging\n"
```

### 8. safe_delete_symbol — Delete if unused

Use this to safely remove a symbol if nothing references it.

```
Tool: safe_delete_symbol
Parameters:
  name_path_pattern: "unused_helper_function"
  relative_path: "[backend-dir]/apps/users/utils.py"
```

## Memory Tools

### Read Memory
```
Tool: read_memory
Parameters:
  memory_name: "project_overview"
```

### Write Memory
```
Tool: write_memory
Parameters:
  memory_name: "my-finding"
  content: "# Finding\n\nDetailed notes about what I discovered."
```

### List Memories
```
Tool: list_memories
Parameters:
  topic: ""   # optional: filter by topic
```

## Workflows

### Workflow A: Understanding a File (Symbol-First)

```
1. get_symbols_overview → Survey the file's structure
2. find_symbol (include_body=false, depth=1) → Inspect specific classes/methods shallowly
3. find_symbol (include_body=true) → Read ONLY the bodies you need to modify
4. ReadFile → Only if you still lack context after symbolic exploration
```

### Workflow B: Refactoring a Symbol

```
1. find_symbol → Confirm the symbol exists and read its body
2. find_referencing_symbols → Find all callers BEFORE changing anything
3. replace_symbol_body → Apply the refactored version
4. find_referencing_symbols again → Update callers whose interface changed
```

### Workflow C: Tracing Data Flow

```
1. search_for_pattern → Find the API endpoint or action name
2. find_symbol → Locate the Redux slice or service that handles it
3. find_referencing_symbols → Trace from action → selector → component
4. find_symbol (include_body=true) → Read only the relevant selector/hook body
```

### Workflow D: Adding a New Feature

```
1. list_memories → Check for architectural notes
2. get_symbols_overview → Survey files in the target area
3. find_symbol (depth=1) → Inspect relevant classes/hooks shallowly
4. find_symbol (include_body=true) → Read only what you need to modify
5. replace_symbol_body / insert_after_symbol → Make precise edits
6. find_referencing_symbols → Verify backward-compatible changes
```

## Token Efficiency Rules

1. **Never read a whole file if you can get what you need symbolically**
2. **Use `find_symbol` with `include_body=false` first**, then `include_body=true` only for symbols you will actually edit
3. **Always pass `relative_path`** to restrict searches to a specific file or directory
4. **Use `depth=1`** on class symbols to see methods without reading their bodies
5. **Prefer `find_symbol` over `search_for_pattern`** for named code entities
6. **Only use `ReadFile` / `cat` as a last resort** — if you've exhausted symbolic options and still need complete context

## Project Scope

These tools work across the entire monorepo:
- `[backend-dir]/` — Backend code (Python/Django, Node/Express, etc.)
- `[frontend-dir]/` — Frontend code (React/Vue/Angular, etc.)
- `.agents/` — YAML agent definitions
- Root-level files

Always use paths relative to the repo root.
