---
name: work-management
description: |
  Break down complex tasks into smaller, actionable subtasks with clear
  dependencies, estimates, and assignments. Optimizes for parallel execution
  and tracks progress across the swarm.
---
# Skill: work-management

Break down complex tasks into smaller, actionable subtasks with clear dependencies, estimates, and assignments. Optimizes for parallel execution and tracks progress across the swarm.

---

## Quick Reference

| Complexity | Duration | Max Subtasks | Strategy |
|------------|----------|--------------|----------|
| Simple | 15-30 min | 1-2 | Do directly |
| Moderate | 1-2 hours | 3-5 | By workflow |
| Complex | 2-4 hours | 6-10 | By component/layer |
| Epic | 4+ hours | 10+ | Multi-level breakdown |

---

## Decomposition Strategies

### 1. By Component
Divide work based on system components that can be developed independently.

**Best for**: Backend features, system architecture, API development

**Components**:
- **UI/Frontend** - User interface, components, styling
- **API/Backend** - Endpoints, controllers, middleware
- **Database** - Schema, migrations, queries
- **Tests** - Unit, integration, e2e tests
- **Infrastructure** - Deployment, CI/CD, configuration

**Example**:
```
Feature: User Authentication
├── UI: Login/Signup forms
├── API: Auth endpoints (login, logout, refresh)
├── Database: Users table, sessions
├── Tests: Auth flow tests
└── Infrastructure: Environment variables, secrets
```

### 2. By Layer
Divide by architectural layers in the tech stack.

**Best for**: Full-stack features, complex integrations

**Layers** (bottom-up):
1. **Data Layer** - Models, schemas, migrations
2. **Business Logic Layer** - Services, utilities, domain logic
3. **API Layer** - Controllers, routes, middleware
4. **Presentation Layer** - UI components, forms, views

**Example**:
```
Feature: Order Management
├── Data: Order model, OrderItem model
├── Business: OrderService, PaymentService
├── API: OrderController, payment webhook
└── Presentation: OrderList, OrderDetail, CheckoutForm
```

### 3. By Workflow
Divide by sequential stages of work.

**Best for**: Process automation, CI/CD, deployment tasks

**Stages**:
1. **Setup** - Prerequisites, scaffolding, configuration
2. **Implementation** - Core functionality
3. **Testing** - Verification, edge cases
4. **Documentation** - README, inline docs
5. **Deployment** - Release, monitoring

**Example**:
```
Task: Deploy new microservice
├── Setup: Create service scaffold, Dockerfile
├── Implementation: Core service logic
├── Testing: Unit tests, integration tests
├── Documentation: API docs, runbook
└── Deployment: K8s manifests, pipeline config
```

### 4. By Feature
Divide into independent user-facing features.

**Best for**: Product development, MVP sprints

**Characteristics**:
- Each feature delivers user value
- Can be developed in parallel
- Can be released independently
- Clear acceptance criteria per feature

**Example**:
```
Epic: E-commerce Platform
├── Feature: Product Catalog (browse, search, filter)
├── Feature: Shopping Cart (add, remove, update qty)
├── Feature: Checkout (payment, shipping, confirmation)
├── Feature: User Accounts (profile, orders history)
└── Feature: Admin Dashboard (inventory, analytics)
```

---

## Task Sizing Rules

### Duration Guidelines

| Size | Duration | Scope | Review Points |
|------|----------|-------|---------------|
| **Simple** | 15-30 min | Single file/function change | Self-review |
| **Moderate** | 1-2 hours | Small feature, 2-3 files | Peer review |
| **Complex** | 2-4 hours | Multi-component feature | Full review + test |
| **Epic** | 4+ hours | Large initiative | Requires breakdown |

### Sizing Checklist

Before finalizing task size, verify:

- [ ] Can this be completed in one focused session?
- [ ] Are requirements clear and unambiguous?
- [ ] Are dependencies identified and available?
- [ ] Is the scope limited to one primary outcome?
- [ ] Can it be tested/verified independently?

### Red Flags (Break Down Further)

- Multiple "and" in description → Split into separate tasks
- More than 5 files affected → Consider component split
- Crosses multiple system boundaries → Use layer strategy
- Requires coordination with 3+ agents → Use workflow strategy

---

## Dependency Management

### Types of Dependencies

| Type | Description | Example |
|------|-------------|---------|
| **Hard** | Cannot start until dependency completes | API needs database schema |
| **Soft** | Can start with stubs/mocks | UI can use mock API |
| **Resource** | Needs shared resource access | Both need same environment |
| **Knowledge** | Needs context from previous work | Documentation needs implementation |

### Critical Path Analysis

Identify the longest dependency chain:

```
Setup → Data Layer → API Layer → Tests → Deploy
   └→ UI Layer ──────┘
```

**Critical Path**: Setup → Data → API → Tests → Deploy (longest chain)
**Parallelizable**: UI Layer can start after Setup

### Managing Dependencies

1. **Identify Early**: Map all dependencies during planning
2. **Break Hard Dependencies**: Use interfaces/mocks when possible
3. **Buffer Time**: Add 20% buffer for critical path tasks
4. **Daily Sync**: Check blockers and adjust assignments

---

## Assignment Strategy

### Agent Matching Matrix

| Task Type | Primary Agent | Fallback Agent |
|-----------|---------------|----------------|
| Database/Schema | 01-Backend | 04-Database |
| API Development | 01-Backend | 09-API |
| UI/Components | 02-Frontend | 03-UI/UX |
| Security | 05-Security | 01-Backend |
| DevOps/Deploy | 06-DevOps | 00-Architect |
| Testing | 08-QA | Any specialist |
| Documentation | 11-TechWriter | Task owner |

### Workload Balancing

```
Assign tasks following these priorities:
1. Match specialist skills to task requirements
2. Distribute evenly across available agents
3. Reserve 20% buffer capacity for urgent issues
4. Assign critical tasks to most experienced agents
```

### Assignment Template

```yaml
subtask:
  id: "TASK-001"
  description: "Implement user authentication API"
  estimated_effort: "2 hours"
  dependencies: ["TASK-000"]  # Database schema
  assigned_to: "01-Backend"
  priority: critical
  rationale: |
    Backend specialist required for auth logic.
    Critical path - blocks all auth-dependent features.
```

---

## Execution Patterns

### Pattern 1: Parallel Development

```
Parent: Build User Dashboard
├── T1: User API endpoints (Backend) ──┐
├── T2: Dashboard UI components ───────┤→ Parallel
├── T3: Chart/visualization library ───┤   Wave
└── T4: Integration & testing ─────────┘   (starts after T1-T3)
```

### Pattern 2: Sequential Pipeline

```
Parent: Deploy Production Release
├── T1: Run test suite ─────→
├── T2: Build artifacts ────→
├── T3: Deploy to staging ──→
├── T4: Smoke tests ────────→
└── T5: Deploy to prod ─────→
```

### Pattern 3: Hub and Spoke

```
Parent: Implement Notification System
├── T1: Core notification service ───────┐
├── T2: Email provider integration ──────┤→ All depend on T1
├── T3: SMS provider integration ────────┤
├── T4: Push notification integration ───┤
└── T5: User preferences management ─────┘
```

---

## Examples

### Example 1: Simple Task (No Decomposition)

```yaml
parent_task:
  description: "Fix typo in login button label"
  complexity: simple
  deadline: "2024-01-15"

action: Execute directly (no subtasks needed)
estimated_time: 15 minutes
```

### Example 2: Moderate Task (Workflow Strategy)

```yaml
parent_task:
  description: "Add password reset feature"
  complexity: moderate
  deadline: "2024-01-20"

subtasks:
  - id: "PR-001"
    description: "Create password reset token model and migration"
    effort: "30 min"
    dependencies: []
    assigned_to: "01-Backend"
    priority: high
    
  - id: "PR-002"
    description: "Implement password reset API endpoints"
    effort: "45 min"
    dependencies: ["PR-001"]
    assigned_to: "01-Backend"
    priority: high
    
  - id: "PR-003"
    description: "Create password reset UI form"
    effort: "30 min"
    dependencies: []
    assigned_to: "02-Frontend"
    priority: medium
    
  - id: "PR-004"
    description: "Integrate UI with API and test"
    effort: "30 min"
    dependencies: ["PR-002", "PR-003"]
    assigned_to: "08-QA"
    priority: medium

execution_order: ["PR-001", "PR-002", "PR-004"]
parallel_groups:
  - ["PR-001", "PR-003"]  # Backend data + Frontend UI
  - ["PR-002"]            # API (after data)
  - ["PR-004"]            # Integration

total_estimated_time: "2 hours"
parallel_efficiency: "25% time saved vs sequential"
```

### Example 3: Complex Task (Component Strategy)

```yaml
parent_task:
  description: "Build real-time chat system"
  complexity: complex
  deadline: "2024-02-01"

subtasks:
  # Infrastructure
  - id: "CHAT-001"
    description: "Setup WebSocket server infrastructure"
    effort: "45 min"
    dependencies: []
    assigned_to: "06-DevOps"
    priority: critical
    
  # Data Layer
  - id: "CHAT-002"
    description: "Create Message and Conversation models"
    effort: "30 min"
    dependencies: []
    assigned_to: "01-Backend"
    priority: critical
    
  # Business Logic
  - id: "CHAT-003"
    description: "Implement message service with validation"
    effort: "45 min"
    dependencies: ["CHAT-002"]
    assigned_to: "01-Backend"
    priority: high
    
  # API Layer
  - id: "CHAT-004"
    description: "Build WebSocket message handlers"
    effort: "1 hour"
    dependencies: ["CHAT-001", "CHAT-003"]
    assigned_to: "09-API"
    priority: high
    
  - id: "CHAT-005"
    description: "Create REST endpoints for chat history"
    effort: "30 min"
    dependencies: ["CHAT-003"]
    assigned_to: "09-API"
    priority: medium
    
  # Presentation
  - id: "CHAT-006"
    description: "Build chat UI components (list, input, bubbles)"
    effort: "1 hour"
    dependencies: []
    assigned_to: "02-Frontend"
    priority: high
    
  - id: "CHAT-007"
    description: "Integrate WebSocket client with UI"
    effort: "45 min"
    dependencies: ["CHAT-004", "CHAT-006"]
    assigned_to: "02-Frontend"
    priority: critical
    
  # Testing
  - id: "CHAT-008"
    description: "Write integration tests for chat flow"
    effort: "45 min"
    dependencies: ["CHAT-005", "CHAT-007"]
    assigned_to: "08-QA"
    priority: medium

execution_order:
  - ["CHAT-001", "CHAT-002", "CHAT-006"]  # Wave 1
  - ["CHAT-003"]                          # Wave 2
  - ["CHAT-004", "CHAT-005"]              # Wave 3
  - ["CHAT-007"]                          # Wave 4
  - ["CHAT-008"]                          # Wave 5

critical_path: ["CHAT-002", "CHAT-003", "CHAT-004", "CHAT-007", "CHAT-008"]
total_estimated_time: "4 hours"
```

### Example 4: Epic Task (Multi-Level Breakdown)

```yaml
parent_task:
  description: "Launch e-commerce platform MVP"
  complexity: epic
  deadline: "2024-03-01"

# Level 1: Feature breakdown
features:
  - id: "FEAT-001"
    name: "Product Catalog"
    complexity: complex
    owner: "02-Frontend"
    
  - id: "FEAT-002"
    name: "Shopping Cart"
    complexity: moderate
    owner: "01-Backend"
    
  - id: "FEAT-003"
    name: "Checkout & Payments"
    complexity: complex
    owner: "05-Security"  # Payment security critical
    
  - id: "FEAT-004"
    name: "User Accounts"
    complexity: moderate
    owner: "01-Backend"

# Level 2: Shopping Cart breakdown example
feature_breakdown:
  FEAT-002:
    - id: "CART-001"
      description: "Create Cart and CartItem models"
      effort: "30 min"
      dependencies: []
      
    - id: "CART-002"
      description: "Build cart API (add, remove, update)"
      effort: "45 min"
      dependencies: ["CART-001"]
      
    - id: "CART-003"
      description: "Create cart UI components"
      effort: "30 min"
      dependencies: []
      
    - id: "CART-004"
      description: "Integrate cart with product catalog"
      effort: "30 min"
      dependencies: ["CART-002", "CART-003", "FEAT-001"]

overall_timeline: "3 weeks"
parallel_tracks: 4
```

---

## Progress Tracking

### Status Values

| Status | Meaning | Next Action |
|--------|---------|-------------|
| `pending` | Not started | Queue for assignment |
| `in-progress` | Actively working | Continue monitoring |
| `blocked` | Waiting on dependency | Resolve blocker |
| `review` | Ready for review | Assign reviewer |
| `done` | Complete | Archive/Mark complete |

### Daily Standup Template

```
Agent: [Agent Name]
Yesterday:
  - Completed: [Task IDs]
  - Blocked on: [Task ID] - waiting for [Dependency]
Today:
  - Working on: [Task IDs]
  - Need help with: [Any blockers]
```

### Burndown Checkpoints

```
At 25% time elapsed: 30% tasks complete (ahead)
At 50% time elapsed: 55% tasks complete (on track)
At 75% time elapsed: 80% tasks complete (slight risk)
At 90% time elapsed: 95% tasks complete (replan if needed)
```

---

## Best Practices

### DO

- ✅ Break tasks until they fit in a single session
- ✅ Define clear acceptance criteria for each subtask
- ✅ Identify and communicate dependencies upfront
- ✅ Assign tasks based on agent strengths
- ✅ Leave buffer time for integration and testing
- ✅ Document decisions and trade-offs

### DON'T

- ❌ Create subtasks smaller than 15 minutes
- ❌ Assign dependent tasks to the same agent for "efficiency"
- ❌ Skip dependency mapping to save time
- ❌ Estimate optimistically - use historical data
- ❌ Forget to account for context switching overhead

---

## Quick Decision Tree

```
Is the task simple (< 30 min)?
  YES → Execute directly
  NO → Continue

Can it be done in 2 hours?
  YES → Use workflow strategy
  NO → Continue

Is it product-facing?
  YES → Use feature strategy
  NO → Continue

Does it span multiple layers?
  YES → Use layer strategy
  NO → Use component strategy
```

---

## Related Skills

- **explore** - Research before decomposing unknown domains
- **code-review** - Verify subtask completion quality
- **documentation** - Document the decomposition decisions
