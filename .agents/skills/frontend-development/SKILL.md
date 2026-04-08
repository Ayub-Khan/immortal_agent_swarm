---
name: frontend-development
description: |
  Frontend development expertise for React, Vue, Angular, and modern CSS.
  Covers component design, state management, performance, accessibility, and testing.
---
# Skill: Frontend Development

---

## 1. Component Architecture

### 1.1 Composition Patterns

#### Container/Presentational Pattern
```tsx
// Container: Handles data fetching and business logic
function UserProfileContainer({ userId }: { userId: string }) {
  const { data, isLoading } = useUserQuery(userId);
  const [updateUser] = useUpdateUserMutation();
  
  if (isLoading) return <Spinner />;
  return <UserProfile user={data} onUpdate={updateUser} />;
}

// Presentational: Pure UI, receives props only
interface UserProfileProps {
  user: User;
  onUpdate: (user: User) => void;
}

function UserProfile({ user, onUpdate }: UserProfileProps) {
  return (
    <Card>
      <Avatar src={user.avatar} alt={user.name} />
      <h2>{user.name}</h2>
      <EditForm initial={user} onSubmit={onUpdate} />
    </Card>
  );
}
```

#### Compound Components
```tsx
// Expose child components for flexible composition
const Select = {
  Root: SelectRoot,
  Trigger: SelectTrigger,
  Content: SelectContent,
  Item: SelectItem,
};

// Usage
<Select.Root>
  <Select.Trigger>Select an option</Select.Trigger>
  <Select.Content>
    <Select.Item value="a">Option A</Select.Item>
    <Select.Item value="b">Option B</Select.Item>
  </Select.Content>
</Select.Root>
```

#### Render Props Pattern
```tsx
interface DataFetcherProps<T> {
  url: string;
  children: (data: T, isLoading: boolean) => React.ReactNode;
}

function DataFetcher<T>({ url, children }: DataFetcherProps<T>) {
  const [data, setData] = useState<T | null>(null);
  const [isLoading, setIsLoading] = useState(true);
  
  useEffect(() => {
    fetch(url)
      .then(r => r.json())
      .then(d => { setData(d); setIsLoading(false); });
  }, [url]);
  
  return <>{children(data as T, isLoading)}</>;
}
```

### 1.2 Props & Type Safety

```tsx
// Extensible component with proper TypeScript
interface ButtonProps extends React.ButtonHTMLAttributes<HTMLButtonElement> {
  variant?: 'primary' | 'secondary' | 'ghost';
  size?: 'sm' | 'md' | 'lg';
  isLoading?: boolean;
  leftIcon?: React.ReactNode;
  rightIcon?: React.ReactNode;
}

const Button = forwardRef<HTMLButtonElement, ButtonProps>(
  ({ variant = 'primary', size = 'md', isLoading, leftIcon, rightIcon, children, ...props }, ref) => {
    return (
      <button
        ref={ref}
        className={cn(buttonVariants({ variant, size }), props.className)}
        disabled={isLoading || props.disabled}
        {...props}
      >
        {isLoading ? <Spinner /> : leftIcon}
        {children}
        {rightIcon}
      </button>
    );
  }
);
Button.displayName = 'Button';
```

### 1.3 Custom Hooks

```tsx
// Encapsulate reusable logic
function useDebounce<T>(value: T, delay: number): T {
  const [debouncedValue, setDebouncedValue] = useState(value);
  
  useEffect(() => {
    const handler = setTimeout(() => setDebouncedValue(value), delay);
    return () => clearTimeout(handler);
  }, [value, delay]);
  
  return debouncedValue;
}

function useLocalStorage<T>(key: string, initialValue: T) {
  const [stored, setStored] = useState<T>(() => {
    try {
      return JSON.parse(localStorage.getItem(key) || 'null') ?? initialValue;
    } catch {
      return initialValue;
    }
  });
  
  const setValue = useCallback((value: T | ((prev: T) => T)) => {
    setStored(prev => {
      const next = value instanceof Function ? value(prev) : value;
      localStorage.setItem(key, JSON.stringify(next));
      return next;
    });
  }, [key]);
  
  return [stored, setValue] as const;
}
```

---

## 2. State Management

### 2.1 React - Context + Reducer

```tsx
// State types
interface AppState {
  user: User | null;
  theme: 'light' | 'dark';
  notifications: Notification[];
}

type Action =
  | { type: 'SET_USER'; payload: User }
  | { type: 'LOGOUT' }
  | { type: 'SET_THEME'; payload: 'light' | 'dark' }
  | { type: 'ADD_NOTIFICATION'; payload: Notification }
  | { type: 'REMOVE_NOTIFICATION'; payload: string };

// Reducer
function appReducer(state: AppState, action: Action): AppState {
  switch (action.type) {
    case 'SET_USER':
      return { ...state, user: action.payload };
    case 'LOGOUT':
      return { ...state, user: null };
    case 'SET_THEME':
      return { ...state, theme: action.payload };
    case 'ADD_NOTIFICATION':
      return { ...state, notifications: [...state.notifications, action.payload] };
    case 'REMOVE_NOTIFICATION':
      return { 
        ...state, 
        notifications: state.notifications.filter(n => n.id !== action.payload) 
      };
    default:
      return state;
  }
}

// Context with Provider
const AppStateContext = createContext<AppState | null>(null);
const AppDispatchContext = createContext<React.Dispatch<Action> | null>(null);

export function AppProvider({ children }: { children: React.ReactNode }) {
  const [state, dispatch] = useReducer(appReducer, {
    user: null,
    theme: 'light',
    notifications: [],
  });
  
  return (
    <AppStateContext.Provider value={state}>
      <AppDispatchContext.Provider value={dispatch}>
        {children}
      </AppDispatchContext.Provider>
    </AppStateContext.Provider>
  );
}

// Custom hooks for consumption
export function useAppState() {
  const context = useContext(AppStateContext);
  if (!context) throw new Error('useAppState must be used within AppProvider');
  return context;
}

export function useAppDispatch() {
  const context = useContext(AppDispatchContext);
  if (!context) throw new Error('useAppDispatch must be used within AppProvider');
  return context;
}
```

### 2.2 React - Zustand (Lightweight)

```tsx
import { create } from 'zustand';
import { devtools, persist } from 'zustand/middleware';

interface UserStore {
  user: User | null;
  isAuthenticated: boolean;
  setUser: (user: User) => void;
  logout: () => void;
}

export const useUserStore = create<UserStore>()(
  devtools(
    persist(
      (set) => ({
        user: null,
        isAuthenticated: false,
        setUser: (user) => set({ user, isAuthenticated: true }),
        logout: () => set({ user: null, isAuthenticated: false }),
      }),
      { name: 'user-storage' }
    ),
    { name: 'UserStore' }
  )
);

// Usage
function UserProfile() {
  const { user, logout } = useUserStore();
  return <div>{user?.name} <button onClick={logout}>Logout</button></div>;
}
```

### 2.3 React - Redux Toolkit + RTK Query

```tsx
import { createSlice, createAsyncThunk, configureStore } from '@reduxjs/toolkit';
import { createApi, fetchBaseQuery } from '@reduxjs/toolkit/query/react';

// Async thunk for complex logic
export const fetchUser = createAsyncThunk(
  'user/fetchUser',
  async (userId: string, { rejectWithValue }) => {
    try {
      const response = await api.getUser(userId);
      return response;
    } catch (error) {
      return rejectWithValue(error.message);
    }
  }
);

// Slice
const userSlice = createSlice({
  name: 'user',
  initialState: { data: null, loading: false, error: null },
  reducers: {
    clearUser: (state) => { state.data = null; },
  },
  extraReducers: (builder) => {
    builder
      .addCase(fetchUser.pending, (state) => { state.loading = true; })
      .addCase(fetchUser.fulfilled, (state, action) => {
        state.loading = false;
        state.data = action.payload;
      })
      .addCase(fetchUser.rejected, (state, action) => {
        state.loading = false;
        state.error = action.payload as string;
      });
  },
});

// RTK Query API
export const apiSlice = createApi({
  reducerPath: 'api',
  baseQuery: fetchBaseQuery({ 
    baseUrl: '/api/v1',
    prepareHeaders: (headers, { getState }) => {
      const token = (getState() as RootState).auth.token;
      if (token) headers.set('authorization', `Bearer ${token}`);
      return headers;
    },
  }),
  tagTypes: ['User', 'Post'],
  endpoints: (builder) => ({
    getUsers: builder.query<User[], void>({
      query: () => '/users',
      providesTags: ['User'],
    }),
    getUser: builder.query<User, string>({
      query: (id) => `/users/${id}`,
      providesTags: (result, error, id) => [{ type: 'User', id }],
    }),
    updateUser: builder.mutation<User, Partial<User>>({
      query: (user) => ({
        url: `/users/${user.id}`,
        method: 'PATCH',
        body: user,
      }),
      invalidatesTags: (result, error, user) => [{ type: 'User', id: user.id }],
    }),
  }),
});

export const { useGetUsersQuery, useGetUserQuery, useUpdateUserMutation } = apiSlice;
```

### 2.4 Vue - Pinia

```ts
import { defineStore } from 'pinia';

export const useUserStore = defineStore('user', {
  state: () => ({
    user: null as User | null,
    loading: false,
    error: null as string | null,
  }),
  
  getters: {
    isAuthenticated: (state) => !!state.user,
    fullName: (state) => state.user ? `${state.user.firstName} ${state.user.lastName}` : '',
  },
  
  actions: {
    async fetchUser(id: string) {
      this.loading = true;
      try {
        this.user = await api.getUser(id);
      } catch (err) {
        this.error = err.message;
      } finally {
        this.loading = false;
      }
    },
    
    logout() {
      this.user = null;
      this.error = null;
    },
  },
  
  persist: true, // With pinia-plugin-persistedstate
});

// Usage in component
<script setup lang="ts">
const userStore = useUserStore();
const fullName = computed(() => userStore.fullName);
</script>
```

---

## 3. Styling Strategies

### 3.1 Tailwind CSS

```tsx
// Utility-first approach with component variants
import { cva, type VariantProps } from 'class-variance-authority';
import { cn } from '@/lib/utils';

const buttonVariants = cva(
  // Base styles
  'inline-flex items-center justify-center rounded-md font-medium transition-colors',
  {
    variants: {
      variant: {
        primary: 'bg-blue-600 text-white hover:bg-blue-700',
        secondary: 'bg-gray-200 text-gray-900 hover:bg-gray-300',
        ghost: 'hover:bg-gray-100',
        danger: 'bg-red-600 text-white hover:bg-red-700',
      },
      size: {
        sm: 'h-8 px-3 text-sm',
        md: 'h-10 px-4 text-base',
        lg: 'h-12 px-6 text-lg',
      },
      fullWidth: {
        true: 'w-full',
      },
    },
    defaultVariants: {
      variant: 'primary',
      size: 'md',
    },
  }
);

export interface ButtonProps
  extends React.ButtonHTMLAttributes<HTMLButtonElement>,
    VariantProps<typeof buttonVariants> {}

export function Button({ className, variant, size, fullWidth, ...props }: ButtonProps) {
  return (
    <button
      className={cn(buttonVariants({ variant, size, fullWidth }), className)}
      {...props}
    />
  );
}
```

### 3.2 CSS Modules

```tsx
// Button.module.css
.button {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  border-radius: 0.375rem;
  font-weight: 500;
  transition: background-color 0.2s;
}

.primary {
  background-color: var(--color-primary);
  color: white;
}

.secondary {
  background-color: var(--color-secondary);
  color: var(--color-text);
}

// Button.tsx
import styles from './Button.module.css';

export function Button({ variant = 'primary', children }: ButtonProps) {
  return (
    <button className={`${styles.button} ${styles[variant]}`}>
      {children}
    </button>
  );
}
```

### 3.3 Styled Components / Emotion

```tsx
import styled, { css } from 'styled-components';

const Button = styled.button<{ variant?: 'primary' | 'secondary'; size?: 'sm' | 'md' | 'lg' }>`
  display: inline-flex;
  align-items: center;
  justify-content: center;
  border-radius: 0.375rem;
  font-weight: 500;
  
  ${({ variant }) => variant === 'primary' && css`
    background-color: ${({ theme }) => theme.colors.primary};
    color: white;
  `}
  
  ${({ size }) => size === 'sm' && css`
    height: 2rem;
    padding: 0 0.75rem;
    font-size: 0.875rem;
  `}
`;

// With theme provider
const theme = {
  colors: {
    primary: '#3b82f6',
    secondary: '#6b7280',
  },
};

<ThemeProvider theme={theme}>
  <Button variant="primary" size="sm">Click me</Button>
</ThemeProvider>
```

---

## 4. Performance Optimization

### 4.1 Memoization

```tsx
import { memo, useMemo, useCallback } from 'react';

// Memoize expensive component
const ExpensiveList = memo(function ExpensiveList({ items, onSelect }: ListProps) {
  return (
    <ul>
      {items.map(item => (
        <ListItem key={item.id} item={item} onSelect={onSelect} />
      ))}
    </ul>
  );
});

// Memoize expensive computation
function DataProcessor({ rawData, filter }: ProcessorProps) {
  const processedData = useMemo(() => {
    return rawData
      .filter(filter)
      .map(transform)
      .sort(compare);
  }, [rawData, filter]);
  
  // Memoize callback to prevent child re-renders
  const handleSelect = useCallback((id: string) => {
    console.log('Selected:', id);
  }, []);
  
  return <ExpensiveList items={processedData} onSelect={handleSelect} />;
}
```

### 4.2 Code Splitting & Lazy Loading

```tsx
import { lazy, Suspense } from 'react';

// Route-based code splitting
const Dashboard = lazy(() => import('./pages/Dashboard'));
const Settings = lazy(() => import('./pages/Settings'));
const AdminPanel = lazy(() => import('./pages/AdminPanel')); // Heavy admin features

function App() {
  return (
    <Suspense fallback={<PageSkeleton />}>
      <Routes>
        <Route path="/" element={<Dashboard />} />
        <Route path="/settings" element={<Settings />} />
        <Route path="/admin" element={<AdminPanel />} />
      </Routes>
    </Suspense>
  );
}

// Component-based code splitting for below-the-fold content
const ReviewsSection = lazy(() => import('./ReviewsSection'));

function ProductPage() {
  const [showReviews, setShowReviews] = useState(false);
  
  return (
    <div>
      <ProductDetails />
      <button onClick={() => setShowReviews(true)}>Show Reviews</button>
      {showReviews && (
        <Suspense fallback={<Spinner />}>
          <ReviewsSection />
        </Suspense>
      )}
    </div>
  );
}
```

### 4.3 Virtualization

```tsx
import { useVirtualizer } from '@tanstack/react-virtual';

function VirtualList({ items }: { items: Item[] }) {
  const parentRef = useRef<HTMLDivElement>(null);
  
  const virtualizer = useVirtualizer({
    count: items.length,
    getScrollElement: () => parentRef.current,
    estimateSize: () => 50, // Average row height
    overscan: 5, // Render 5 items above/below viewport
  });
  
  return (
    <div ref={parentRef} style={{ height: '400px', overflow: 'auto' }}>
      <div style={{ height: `${virtualizer.getTotalSize()}px`, position: 'relative' }}>
        {virtualizer.getVirtualItems().map((virtualItem) => (
          <div
            key={virtualItem.key}
            style={{
              position: 'absolute',
              top: 0,
              left: 0,
              width: '100%',
              height: `${virtualItem.size}px`,
              transform: `translateY(${virtualItem.start}px)`,
            }}
          >
            {items[virtualItem.index].name}
          </div>
        ))}
      </div>
    </div>
  );
}
```

### 4.4 Bundle Optimization

```tsx
// Tree-shakeable imports - import specific functions
import { debounce } from 'lodash-es'; // NOT import _ from 'lodash'

// Dynamic imports for heavy libraries
async function generatePDF(data: Data) {
  const { jsPDF } = await import('jspdf');
  const doc = new jsPDF();
  // ... generate PDF
}

// Use webpack/vite bundle analyzer to identify large dependencies
// npm run analyze
```

---

## 5. Accessibility (a11y)

### 5.1 Semantic HTML

```tsx
// ✅ Good: Semantic elements provide built-in accessibility
function Article({ title, content, author, date }: ArticleProps) {
  return (
    <article>
      <header>
        <h1>{title}</h1>
        <p>
          By <a href={author.url}>{author.name}</a> on 
          <time dateTime={date.toISOString()}>{date.toLocaleDateString()}</time>
        </p>
      </header>
      <main>{content}</main>
      <footer>
        <nav aria-label="Article navigation">
          <a href="/prev">Previous</a>
          <a href="/next">Next</a>
        </nav>
      </footer>
    </article>
  );
}

// ❌ Bad: Div soup requires manual ARIA
<div class="article">
  <div class="header">
    <div class="title">{title}</div> {/* Not announced as heading */}
  </div>
</div>
```

### 5.2 ARIA Attributes

```tsx
interface ModalProps {
  isOpen: boolean;
  onClose: () => void;
  title: string;
  children: React.ReactNode;
}

function Modal({ isOpen, onClose, title, children }: ModalProps) {
  const titleId = useId();
  
  if (!isOpen) return null;
  
  return (
    <div
      role="dialog"
      aria-modal="true"
      aria-labelledby={titleId}
      aria-describedby="modal-description"
    >
      <div role="document">
        <h2 id={titleId}>{title}</h2>
        <div id="modal-description">{children}</div>
        <button onClick={onClose} aria-label="Close modal">
          <CloseIcon aria-hidden="true" />
        </button>
      </div>
    </div>
  );
}

// Live regions for dynamic updates
function StatusMessage({ message }: { message: string }) {
  return (
    <div role="status" aria-live="polite" aria-atomic="true">
      {message}
    </div>
  );
}

// Form labeling
function TextField({ label, error, ...props }: TextFieldProps) {
  const errorId = useId();
  const labelId = useId();
  
  return (
    <div>
      <label id={labelId} htmlFor={props.id}>
        {label}
      </label>
      <input
        {...props}
        aria-labelledby={labelId}
        aria-invalid={!!error}
        aria-describedby={error ? errorId : undefined}
      />
      {error && (
        <span id={errorId} role="alert">
          {error}
        </span>
      )}
    </div>
  );
}
```

### 5.3 Keyboard Navigation

```tsx
import { useRef, useEffect } from 'react';

function DropdownMenu({ items }: { items: MenuItem[] }) {
  const [isOpen, setIsOpen] = useState(false);
  const [focusedIndex, setFocusedIndex] = useState(-1);
  const buttonRef = useRef<HTMLButtonElement>(null);
  const menuRef = useRef<HTMLDivElement>(null);
  
  useEffect(() => {
    if (isOpen && menuRef.current) {
      const firstItem = menuRef.current.querySelector('[role="menuitem"]');
      (firstItem as HTMLElement)?.focus();
    }
  }, [isOpen]);
  
  const handleKeyDown = (e: React.KeyboardEvent) => {
    switch (e.key) {
      case 'ArrowDown':
        e.preventDefault();
        setFocusedIndex(i => Math.min(i + 1, items.length - 1));
        break;
      case 'ArrowUp':
        e.preventDefault();
        setFocusedIndex(i => Math.max(i - 1, 0));
        break;
      case 'Escape':
        setIsOpen(false);
        buttonRef.current?.focus();
        break;
      case 'Home':
        e.preventDefault();
        setFocusedIndex(0);
        break;
      case 'End':
        e.preventDefault();
        setFocusedIndex(items.length - 1);
        break;
    }
  };
  
  return (
    <div>
      <button
        ref={buttonRef}
        onClick={() => setIsOpen(!isOpen)}
        aria-expanded={isOpen}
        aria-haspopup="true"
      >
        Menu
      </button>
      {isOpen && (
        <div
          ref={menuRef}
          role="menu"
          onKeyDown={handleKeyDown}
        >
          {items.map((item, index) => (
            <div
              key={item.id}
              role="menuitem"
              tabIndex={focusedIndex === index ? 0 : -1}
              onClick={item.onClick}
            >
              {item.label}
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
```

### 5.4 Focus Management

```tsx
// Focus trap for modals
function useFocusTrap(isActive: boolean, containerRef: RefObject<HTMLElement>) {
  useEffect(() => {
    if (!isActive || !containerRef.current) return;
    
    const container = containerRef.current;
    const focusableElements = container.querySelectorAll(
      'button, [href], input, select, textarea, [tabindex]:not([tabindex="-1"])'
    );
    const firstElement = focusableElements[0] as HTMLElement;
    const lastElement = focusableElements[focusableElements.length - 1] as HTMLElement;
    
    const handleKeyDown = (e: KeyboardEvent) => {
      if (e.key !== 'Tab') return;
      
      if (e.shiftKey && document.activeElement === firstElement) {
        e.preventDefault();
        lastElement.focus();
      } else if (!e.shiftKey && document.activeElement === lastElement) {
        e.preventDefault();
        firstElement.focus();
      }
    };
    
    container.addEventListener('keydown', handleKeyDown);
    firstElement?.focus();
    
    return () => container.removeEventListener('keydown', handleKeyDown);
  }, [isActive, containerRef]);
}

// Skip link for keyboard users
function SkipLink() {
  return (
    <a
      href="#main-content"
      className="sr-only focus:not-sr-only focus:absolute focus:top-4 focus:left-4 focus:z-50 focus:bg-white focus:px-4 focus:py-2"
    >
      Skip to main content
    </a>
  );
}
```

### 5.5 Accessibility Testing Checklist

```tsx
// Automated testing with jest-axe
import { render } from '@testing-library/react';
import { axe, toHaveNoViolations } from 'jest-axe';

expect.extend(toHaveNoViolations);

test('should have no accessibility violations', async () => {
  const { container } = render(<MyComponent />);
  const results = await axe(container);
  expect(results).toHaveNoViolations();
});
```

**Manual Testing Checklist:**
- [ ] Navigate entire app using only keyboard (Tab, Enter, Space, Arrows)
- [ ] Test with screen reader (NVDA, JAWS, VoiceOver)
- [ ] Verify color contrast ratios (WCAG AA: 4.5:1 for text, 3:1 for large text)
- [ ] Check focus indicators are visible
- [ ] Test zoom up to 400% without loss of functionality
- [ ] Verify form errors are announced to screen readers

---

## 6. Testing Strategies

### 6.1 Unit Testing (Vitest/Jest)

```tsx
// Component unit test
import { describe, it, expect, vi } from 'vitest';
import { render, screen, fireEvent } from '@testing-library/react';
import { Button } from './Button';

describe('Button', () => {
  it('renders with correct text', () => {
    render(<Button>Click me</Button>);
    expect(screen.getByRole('button', { name: /click me/i })).toBeInTheDocument();
  });
  
  it('calls onClick when clicked', () => {
    const handleClick = vi.fn();
    render(<Button onClick={handleClick}>Click me</Button>);
    fireEvent.click(screen.getByRole('button'));
    expect(handleClick).toHaveBeenCalledTimes(1);
  });
  
  it('is disabled when loading', () => {
    render(<Button isLoading>Loading</Button>);
    expect(screen.getByRole('button')).toBeDisabled();
  });
  
  it('applies variant classes correctly', () => {
    const { container } = render(<Button variant="danger">Delete</Button>);
    expect(container.firstChild).toHaveClass('bg-red-600');
  });
});

// Hook unit test
import { renderHook, act } from '@testing-library/react';
import { useCounter } from './useCounter';

describe('useCounter', () => {
  it('increments count', () => {
    const { result } = renderHook(() => useCounter());
    
    act(() => {
      result.current.increment();
    });
    
    expect(result.current.count).toBe(1);
  });
});
```

### 6.2 Integration Testing (React Testing Library)

```tsx
// Test user flows, not implementation
describe('User Registration Flow', () => {
  it('allows user to register', async () => {
    render(<RegistrationPage />);
    
    // Fill form
    await userEvent.type(screen.getByLabelText(/email/i), 'test@example.com');
    await userEvent.type(screen.getByLabelText(/password/i), 'password123');
    await userEvent.type(screen.getByLabelText(/confirm password/i), 'password123');
    
    // Submit
    await userEvent.click(screen.getByRole('button', { name: /sign up/i }));
    
    // Verify success state
    await waitFor(() => {
      expect(screen.getByText(/registration successful/i)).toBeInTheDocument();
    });
  });
  
  it('shows validation errors for invalid input', async () => {
    render(<RegistrationPage />);
    
    await userEvent.click(screen.getByRole('button', { name: /sign up/i }));
    
    expect(await screen.findByText(/email is required/i)).toBeInTheDocument();
    expect(screen.getByText(/password is required/i)).toBeInTheDocument();
  });
});

// Mock API calls
import { http, HttpResponse } from 'msw';
import { server } from './mocks/server';

describe('Data Fetching', () => {
  it('displays loading state then data', async () => {
    server.use(
      http.get('/api/users', () => {
        return HttpResponse.json([{ id: 1, name: 'John' }]);
      })
    );
    
    render(<UserList />);
    
    expect(screen.getByText(/loading/i)).toBeInTheDocument();
    expect(await screen.findByText('John')).toBeInTheDocument();
  });
  
  it('handles errors gracefully', async () => {
    server.use(
      http.get('/api/users', () => {
        return new HttpResponse(null, { status: 500 });
      })
    );
    
    render(<UserList />);
    
    expect(await screen.findByText(/failed to load users/i)).toBeInTheDocument();
  });
});
```

### 6.3 E2E Testing (Playwright/Cypress)

```tsx
// Playwright example
test('user can complete checkout', async ({ page }) => {
  // Login
  await page.goto('/login');
  await page.fill('[data-testid="email"]', 'user@example.com');
  await page.fill('[data-testid="password"]', 'password');
  await page.click('[data-testid="submit"]');
  
  // Add to cart
  await page.goto('/products');
  await page.click('[data-testid="product-1"]');
  await page.click('[data-testid="add-to-cart"]');
  
  // Checkout
  await page.goto('/cart');
  await page.click('[data-testid="checkout"]');
  await page.fill('[data-testid="card-number"]', '4242424242424242');
  await page.click('[data-testid="place-order"]');
  
  // Verify success
  await expect(page.locator('[data-testid="success-message"]')).toBeVisible();
});

// Cypress example
describe('Shopping Cart', () => {
  beforeEach(() => {
    cy.login('user@example.com', 'password');
  });
  
  it('persists cart across sessions', () => {
    cy.visit('/products');
    cy.get('[data-testid="product-1"]').click();
    cy.get('[data-testid="add-to-cart"]').click();
    
    cy.clearCookies();
    cy.login('user@example.com', 'password');
    
    cy.visit('/cart');
    cy.get('[data-testid="cart-item"]').should('have.length', 1);
  });
});
```

### 6.4 Visual Regression Testing

```tsx
// Storybook + Chromatic/Loki
export default {
  title: 'Components/Button',
  component: Button,
};

export const Primary = {
  args: {
    variant: 'primary',
    children: 'Primary Button',
  },
};

export const Loading = {
  args: {
    isLoading: true,
    children: 'Loading...',
  },
};

export const AllVariants = () => (
  <div className="space-y-4">
    <Button variant="primary">Primary</Button>
    <Button variant="secondary">Secondary</Button>
    <Button variant="ghost">Ghost</Button>
  </div>
);
```

### 6.5 Test Organization

```
src/
├── components/
│   ├── Button/
│   │   ├── Button.tsx
│   │   ├── Button.test.tsx          # Co-located unit tests
│   │   └── Button.stories.tsx       # Storybook stories
│   └── Card/
│       ├── Card.tsx
│       └── Card.test.tsx
├── hooks/
│   ├── useAuth.ts
│   └── useAuth.test.ts
├── pages/
│   └── Dashboard/
│       └── Dashboard.e2e.test.ts    # E2E tests
└── tests/
    ├── setup.ts                      # Test setup
    ├── mocks/
    │   ├── server.ts                 # MSW server
    │   └── handlers.ts               # API mocks
    └── fixtures/
        └── users.json                # Test data
```

---

## 7. Framework-Specific Guidelines

### 7.1 React Best Practices

```tsx
// Use functional components with hooks
// ✅ Good
function UserProfile({ userId }: { userId: string }) {
  const { data, isLoading } = useUser(userId);
  const [isEditing, setIsEditing] = useState(false);
  
  if (isLoading) return <Spinner />;
  
  return (
    <div>
      <h1>{data.name}</h1>
      {isEditing ? <EditForm user={data} /> : <UserDetails user={data} />}
    </div>
  );
}

// Keep components focused (Single Responsibility)
// ✅ Good: Separate concerns
function UserDashboard() {
  return (
    <Layout>
      <UserProfile />
      <UserSettings />
      <ActivityFeed />
    </Layout>
  );
}

// Use React.memo judiciously
const ExpensiveComponent = memo(function ExpensiveComponent({ data }) {
  // Only re-render when data actually changes
  return <div>{/* expensive render */}</div>;
}, (prevProps, nextProps) => {
  return prevProps.data.id === nextProps.data.id;
});
```

### 7.2 Vue 3 Composition API

```vue
<script setup lang="ts">
import { ref, computed, watch, onMounted } from 'vue';

// Props with defaults
interface Props {
  userId: string;
  initialExpanded?: boolean;
}

const props = withDefaults(defineProps<Props>(), {
  initialExpanded: false,
});

// Emits
const emit = defineEmits<{
  (e: 'update', user: User): void;
  (e: 'delete', id: string): void;
}>();

// Reactive state
const isExpanded = ref(props.initialExpanded);
const user = ref<User | null>(null);
const loading = ref(false);

// Computed
const fullName = computed(() => {
  if (!user.value) return '';
  return `${user.value.firstName} ${user.value.lastName}`;
});

// Watchers
watch(() => props.userId, async (newId) => {
  loading.value = true;
  user.value = await fetchUser(newId);
  loading.value = false;
}, { immediate: true });

// Lifecycle
onMounted(() => {
  console.log('Component mounted');
});

// Methods
function handleUpdate() {
  if (user.value) {
    emit('update', user.value);
  }
}
</script>

<template>
  <div class="user-card" :class="{ expanded: isExpanded }">
    <h2>{{ fullName }}</h2>
    <button @click="isExpanded = !isExpanded">
      {{ isExpanded ? 'Collapse' : 'Expand' }}
    </button>
  </div>
</template>
```

### 7.3 Angular Standalone Components

```ts
// user-profile.component.ts
import { Component, input, output, inject } from '@angular/core';
import { CommonModule } from '@angular/common';
import { UserService } from './user.service';

@Component({
  selector: 'app-user-profile',
  standalone: true,
  imports: [CommonModule],
  template: `
    @if (user(); as u) {
      <div class="profile">
        <h2>{{ u.name }}</h2>
        <button (click)="onUpdate.emit(u)">Update</button>
      </div>
    } @else {
      <p>Loading...</p>
    }
  `,
})
export class UserProfileComponent {
  private userService = inject(UserService);
  
  // Signal inputs (Angular 16.1+)
  userId = input.required<string>();
  
  // Outputs
  onUpdate = output<User>();
  onDelete = output<string>();
  
  // Computed signal
  user = computed(() => this.userService.getUser(this.userId()));
}
```

---

## 8. Project Structure

```
my-app/
├── public/                      # Static assets
├── src/
│   ├── app/                     # App-level code
│   │   ├── layout.tsx           # Root layout
│   │   ├── page.tsx             # Root page
│   │   └── providers.tsx        # Context providers
│   ├── components/              # Shared components
│   │   ├── ui/                  # Primitive UI components
│   │   │   ├── button.tsx
│   │   │   ├── input.tsx
│   │   │   └── card.tsx
│   │   └── composite/           # Composite components
│   │       ├── navbar.tsx
│   │       └── footer.tsx
│   ├── features/                # Feature-based modules
│   │   ├── auth/
│   │   │   ├── components/
│   │   │   ├── hooks/
│   │   │   ├── services/
│   │   │   └── types.ts
│   │   └── dashboard/
│   ├── hooks/                   # Global hooks
│   ├── lib/                     # Utilities
│   │   ├── utils.ts             # General utilities
│   │   └── api.ts               # API client
│   ├── styles/                  # Global styles
│   └── types/                   # Global types
├── tests/
├── .eslintrc.js
├── .prettierrc
├── tailwind.config.ts
├── tsconfig.json
└── vite.config.ts
```

---

## 9. Common Patterns

### 9.1 Error Boundaries

```tsx
import { Component, ErrorInfo, ReactNode } from 'react';

interface Props {
  children: ReactNode;
  fallback?: ReactNode;
}

interface State {
  hasError: boolean;
  error?: Error;
}

export class ErrorBoundary extends Component<Props, State> {
  state: State = { hasError: false };
  
  static getDerivedStateFromError(error: Error): State {
    return { hasError: true, error };
  }
  
  componentDidCatch(error: Error, errorInfo: ErrorInfo) {
    console.error('Error caught by boundary:', error, errorInfo);
    // Send to error tracking service
    logErrorToService(error, errorInfo);
  }
  
  render() {
    if (this.state.hasError) {
      return this.props.fallback || (
        <div className="error-fallback">
          <h2>Something went wrong</h2>
          <button onClick={() => this.setState({ hasError: false })}>
            Try again
          </button>
        </div>
      );
    }
    
    return this.props.children;
  }
}
```

### 9.2 Loading States

```tsx
// Skeleton loading
function CardSkeleton() {
  return (
    <div className="animate-pulse">
      <div className="h-48 bg-gray-200 rounded-t-lg" />
      <div className="p-4 space-y-3">
        <div className="h-4 bg-gray-200 rounded w-3/4" />
        <div className="h-4 bg-gray-200 rounded w-1/2" />
      </div>
    </div>
  );
}

// Async component wrapper
interface AsyncBoundaryProps {
  children: React.ReactNode;
  loading?: React.ReactNode;
  error?: React.ReactNode;
}

function AsyncBoundary({ children, loading, error }: AsyncBoundaryProps) {
  return (
    <Suspense fallback={loading || <CardSkeleton />}>
      <ErrorBoundary fallback={error}>
        {children}
      </ErrorBoundary>
    </Suspense>
  );
}
```

---

## 10. Tooling

| Category | Recommended Tools |
|----------|-------------------|
| Build | Vite, Next.js, Remix |
| Linting | ESLint, Prettier |
| Testing | Vitest, React Testing Library, Playwright |
| Styling | Tailwind CSS, CSS Modules |
| State | Zustand, Redux Toolkit, Pinia |
| Query | TanStack Query, RTK Query, SWR |
| Forms | React Hook Form, Formik |
| Animation | Framer Motion, GSAP |
| Icons | Lucide, Heroicons |
| UI Components | Radix UI, Headless UI, shadcn/ui |

---

## References

- [React Documentation](https://react.dev)
- [Vue Documentation](https://vuejs.org)
- [Angular Documentation](https://angular.io)
- [Web Accessibility Initiative (WAI)](https://www.w3.org/WAI/)
- [WCAG 2.1 Guidelines](https://www.w3.org/WAI/WCAG21/quickref/)
- [MDN Web Docs](https://developer.mozilla.org)
