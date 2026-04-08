---
name: state-management
description: |
  State management patterns and libraries for modern frontend applications.
  Covers Redux, Zustand, Jotai, React Query/SWR for server state,
  normalization techniques, selectors, and time-travel debugging.
  
  Use when: Designing state architecture, Choosing state management library, Implementing global state, Handling server state, Optimizing state updates.
---


# State Management

Comprehensive guide to state management patterns and libraries for modern frontend applications.

## Overview

State management is the backbone of interactive applications. This skill covers:
- **Client State**: UI state, user preferences, form data
- **Server State**: API data, caching, synchronization
- **URL State**: Route parameters, query strings
- **Form State**: Validation, submission, dirty tracking

## Library Selection Guide

| Library | Best For | Bundle Size | Learning Curve |
|---------|----------|-------------|----------------|
| **Zustand** | Simple global state | 1KB | Low |
| **Jotai** | Atomic state, derived state | 3KB | Medium |
| **Redux Toolkit** | Complex apps, time-travel | 11KB | Medium |
| **TanStack Query** | Server state, caching | 12KB | Low |
| **Pinia** | Vue applications | 1KB | Low |
| **MobX** | OOP-style reactive state | 16KB | Medium |

---

## 1. Zustand (Recommended for React)

### 1.1 Basic Store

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

### 1.2 Slices Pattern (Multiple Stores)

```tsx
// slices/counterSlice.ts
export interface CounterSlice {
  count: number;
  increment: () => void;
  decrement: () => void;
}

export const createCounterSlice = (set: any): CounterSlice => ({
  count: 0,
  increment: () => set((state: any) => ({ count: state.count + 1 })),
  decrement: () => set((state: any) => ({ count: state.count - 1 })),
});

// slices/userSlice.ts
export interface UserSlice {
  user: User | null;
  setUser: (user: User) => void;
}

export const createUserSlice = (set: any): UserSlice => ({
  user: null,
  setUser: (user) => set({ user }),
});

// store.ts - Combine slices
import { create } from 'zustand';
import { createCounterSlice, CounterSlice } from './slices/counterSlice';
import { createUserSlice, UserSlice } from './slices/userSlice';

type Store = CounterSlice & UserSlice;

export const useStore = create<Store>((set) => ({
  ...createCounterSlice(set),
  ...createUserSlice(set),
}));
```

### 1.3 Derived State with Selectors

```tsx
import { create } from 'zustand';
import { useShallow } from 'zustand/react/shallow';

interface CartStore {
  items: CartItem[];
  coupon: Coupon | null;
}

export const useCartStore = create<CartStore>(() => ({
  items: [],
  coupon: null,
}));

// Selector functions (memoized)
const selectCartTotals = (state: CartStore) => {
  const subtotal = state.items.reduce((sum, item) => sum + item.price * item.quantity, 0);
  const discount = state.coupon ? subtotal * state.coupon.discountPercent : 0;
  const total = subtotal - discount;
  const itemCount = state.items.reduce((count, item) => count + item.quantity, 0);
  
  return { subtotal, discount, total, itemCount };
};

// Component usage - only re-renders when derived values change
function CartSummary() {
  const { total, itemCount } = useCartStore(useShallow(selectCartTotals));
  
  return (
    <div>
      <span>{itemCount} items</span>
      <span>Total: ${total.toFixed(2)}</span>
    </div>
  );
}
```

---

## 2. Redux Toolkit

### 2.1 Modern Redux Setup

```tsx
// store.ts
import { configureStore } from '@reduxjs/toolkit';
import { setupListeners } from '@reduxjs/toolkit/query';
import { apiSlice } from './apiSlice';
import authReducer from './authSlice';

export const store = configureStore({
  reducer: {
    auth: authReducer,
    [apiSlice.reducerPath]: apiSlice.reducer,
  },
  middleware: (getDefaultMiddleware) =>
    getDefaultMiddleware().concat(apiSlice.middleware),
});

setupListeners(store.dispatch);

export type RootState = ReturnType<typeof store.getState>;
export type AppDispatch = typeof store.dispatch;
```

### 2.2 Slice with Async Thunks

```tsx
// authSlice.ts
import { createSlice, createAsyncThunk, PayloadAction } from '@reduxjs/toolkit';

interface AuthState {
  user: User | null;
  token: string | null;
  loading: boolean;
  error: string | null;
}

const initialState: AuthState = {
  user: null,
  token: localStorage.getItem('token'),
  loading: false,
  error: null,
};

// Async thunk for login
export const loginUser = createAsyncThunk(
  'auth/loginUser',
  async (credentials: LoginCredentials, { rejectWithValue }) => {
    try {
      const response = await api.login(credentials);
      localStorage.setItem('token', response.token);
      return response;
    } catch (error: any) {
      return rejectWithValue(error.message);
    }
  }
);

const authSlice = createSlice({
  name: 'auth',
  initialState,
  reducers: {
    logout: (state) => {
      state.user = null;
      state.token = null;
      localStorage.removeItem('token');
    },
    clearError: (state) => {
      state.error = null;
    },
  },
  extraReducers: (builder) => {
    builder
      .addCase(loginUser.pending, (state) => { state.loading = true; })
      .addCase(loginUser.fulfilled, (state, action) => {
        state.loading = false;
        state.user = action.payload.user;
        state.token = action.payload.token;
      })
      .addCase(loginUser.rejected, (state, action) => {
        state.loading = false;
        state.error = action.payload as string;
      });
  },
});

export const { logout, clearError } = authSlice.actions;
export default authSlice.reducer;
```

### 2.3 Normalized State Structure

```tsx
// Normalized state shape for efficient updates
interface NormalizedState<T> {
  ids: string[];
  entities: Record<string, T>;
}

// entitiesSlice.ts
import { createSlice, createEntityAdapter, PayloadAction } from '@reduxjs/toolkit';

interface Post {
  id: string;
  title: string;
  content: string;
  authorId: string;
  tags: string[];
}

// Create entity adapter with sort comparator
const postsAdapter = createEntityAdapter<Post>({
  sortComparer: (a, b) => a.title.localeCompare(b.title),
});

const postsSlice = createSlice({
  name: 'posts',
  initialState: postsAdapter.getInitialState({
    loading: false,
    error: null,
  }),
  reducers: {
    addPost: postsAdapter.addOne,
    addPosts: postsAdapter.addMany,
    updatePost: postsAdapter.updateOne,
    removePost: postsAdapter.removeOne,
    upsertPost: postsAdapter.upsertOne,
    
    // Custom reducer for complex update
    addTagToPost: (state, action: PayloadAction<{ postId: string; tag: string }>) => {
      const { postId, tag } = action.payload;
      const post = state.entities[postId];
      if (post && !post.tags.includes(tag)) {
        post.tags.push(tag);
      }
    },
  },
});

// Generated selectors
export const {
  selectAll: selectAllPosts,
  selectById: selectPostById,
  selectIds: selectPostIds,
  selectEntities: selectPostEntities,
  selectTotal: selectTotalPosts,
} = postsAdapter.getSelectors((state: RootState) => state.posts);

// Custom selectors with reselect
import { createSelector } from '@reduxjs/toolkit';

export const selectPostsByAuthor = createSelector(
  [selectAllPosts, (state: RootState, authorId: string) => authorId],
  (posts, authorId) => posts.filter((post) => post.authorId === authorId)
);

export const selectPostsByTag = createSelector(
  [selectAllPosts, (state: RootState, tag: string) => tag],
  (posts, tag) => posts.filter((post) => post.tags.includes(tag))
);
```

---

## 3. Jotai (Atomic State)

### 3.1 Atoms and Derived Atoms

```tsx
import { atom, useAtom, useSetAtom, useAtomValue } from 'jotai';
import { atomWithStorage, atomWithQuery } from 'jotai/utils';

// Primitive atoms
const countAtom = atom(0);
const userAtom = atom<User | null>(null);

// Derived atoms (computed)
const doubledCountAtom = atom((get) => get(countAtom) * 2);

// Writable derived atom
const decrementCountAtom = atom(
  (get) => get(countAtom),
  (get, set, decrementBy: number) => {
    set(countAtom, get(countAtom) - decrementBy);
  }
);

// Async atom
const userDataAtom = atom(async (get) => {
  const user = get(userAtom);
  if (!user) return null;
  const response = await fetch(`/api/users/${user.id}`);
  return response.json();
});

// Atom with localStorage persistence
const themeAtom = atomWithStorage<'light' | 'dark'>('theme', 'light');

// Components
function Counter() {
  const [count, setCount] = useAtom(countAtom);
  const doubled = useAtomValue(doubledCountAtom);
  const decrement = useSetAtom(decrementCountAtom);
  
  return (
    <div>
      <p>Count: {count}</p>
      <p>Doubled: {doubled}</p>
      <button onClick={() => setCount((c) => c + 1)}>+</button>
      <button onClick={() => decrement(1)}>-</button>
    </div>
  );
}
```

### 3.2 Atom Families

```tsx
import { atomFamily } from 'jotai/utils';

// Atom family for list items
const todoAtomFamily = atomFamily((id: string) =>
  atom({ id, text: '', completed: false })
);

// Component for individual todo (only re-renders when this todo changes)
function TodoItem({ id }: { id: string }) {
  const [todo, setTodo] = useAtom(todoAtomFamily(id));
  
  return (
    <li>
      <input
        type="checkbox"
        checked={todo.completed}
        onChange={(e) =>
          setTodo((prev) => ({ ...prev, completed: e.target.checked }))
        }
      />
      <span>{todo.text}</span>
    </li>
  );
}
```

---

## 4. TanStack Query (Server State)

### 4.1 Basic Queries and Mutations

```tsx
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';

// Query keys for cache management
const queryKeys = {
  todos: ['todos'] as const,
  todo: (id: string) => ['todos', id] as const,
  user: (id: string) => ['users', id] as const,
};

// Fetch function
const fetchTodos = async (): Promise<Todo[]> => {
  const response = await fetch('/api/todos');
  if (!response.ok) throw new Error('Failed to fetch todos');
  return response.json();
};

// Component
function TodoList() {
  const { data, isLoading, error } = useQuery({
    queryKey: queryKeys.todos,
    queryFn: fetchTodos,
    staleTime: 5 * 60 * 1000, // 5 minutes
    gcTime: 10 * 60 * 1000,   // 10 minutes (formerly cacheTime)
  });

  if (isLoading) return <Spinner />;
  if (error) return <ErrorMessage error={error} />;

  return (
    <ul>
      {data?.map((todo) => <TodoItem key={todo.id} todo={todo} />)}
    </ul>
  );
}

// Mutation with optimistic updates
function AddTodoForm() {
  const queryClient = useQueryClient();
  
  const mutation = useMutation({
    mutationFn: (newTodo: NewTodo) =>
      fetch('/api/todos', {
        method: 'POST',
        body: JSON.stringify(newTodo),
      }).then((r) => r.json()),
    
    // Optimistic update
    onMutate: async (newTodo) => {
      await queryClient.cancelQueries({ queryKey: queryKeys.todos });
      const previousTodos = queryClient.getQueryData<Todo[]>(queryKeys.todos);
      
      queryClient.setQueryData<Todo[]>(queryKeys.todos, (old) => [
        ...(old || []),
        { ...newTodo, id: Date.now().toString(), completed: false },
      ]);
      
      return { previousTodos };
    },
    
    onError: (err, newTodo, context) => {
      queryClient.setQueryData(queryKeys.todos, context?.previousTodos);
    },
    
    onSettled: () => {
      queryClient.invalidateQueries({ queryKey: queryKeys.todos });
    },
  });

  return (
    <form onSubmit={(e) => {
      e.preventDefault();
      mutation.mutate({ text: e.currentTarget.text.value });
    }}>
      <input name="text" />
      <button type="submit" disabled={mutation.isPending}>
        Add Todo
      </button>
    </form>
  );
}
```

### 4.2 Infinite Queries (Pagination)

```tsx
import { useInfiniteQuery } from '@tanstack/react-query';

interface PaginatedResponse<T> {
  data: T[];
  nextCursor: string | null;
}

function InfinitePostList() {
  const { data, fetchNextPage, hasNextPage, isFetchingNextPage } = useInfiniteQuery({
    queryKey: ['posts'],
    queryFn: async ({ pageParam }): Promise<PaginatedResponse<Post>> => {
      const response = await fetch(`/api/posts?cursor=${pageParam || ''}`);
      return response.json();
    },
    getNextPageParam: (lastPage) => lastPage.nextCursor,
    initialPageParam: null as string | null,
  });

  const posts = data?.pages.flatMap((page) => page.data) || [];

  return (
    <div>
      {posts.map((post) => <PostCard key={post.id} post={post} />)}
      
      {hasNextPage && (
        <button
          onClick={() => fetchNextPage()}
          disabled={isFetchingNextPage}
        >
          {isFetchingNextPage ? 'Loading...' : 'Load More'}
        </button>
      )}
    </div>
  );
}
```

### 4.3 Query Invalidation Strategies

```tsx
const queryClient = new QueryClient({
  defaultOptions: {
    queries: {
      staleTime: 1000 * 60 * 5, // 5 minutes
      gcTime: 1000 * 60 * 30,   // 30 minutes
      refetchOnWindowFocus: false,
      retry: 3,
      retryDelay: (attemptIndex) => Math.min(1000 * 2 ** attemptIndex, 30000),
    },
  },
});

// Strategic invalidation
function useTodoMutations() {
  const queryClient = useQueryClient();
  
  const invalidateTodoQueries = () => {
    // Invalidate all todo-related queries
    queryClient.invalidateQueries({ queryKey: ['todos'] });
  };
  
  const optimisticUpdate = (todoId: string, updates: Partial<Todo>) => {
    queryClient.setQueryData(
      queryKeys.todo(todoId),
      (old: Todo | undefined) => old ? { ...old, ...updates } : old
    );
  };
  
  return { invalidateTodoQueries, optimisticUpdate };
}
```

---

## 5. SWR (Alternative to React Query)

```tsx
import useSWR, { SWRConfig, mutate } from 'swr';

const fetcher = (url: string) => fetch(url).then((r) => r.json());

// Basic usage
function Profile() {
  const { data, error, isLoading } = useSWR('/api/user', fetcher);
  
  if (isLoading) return <div>Loading...</div>;
  if (error) return <div>Error loading profile</div>;
  
  return <div>Hello, {data.name}!</div>;
}

// Global configuration
function App() {
  return (
    <SWRConfig
      value={{
        fetcher,
        refreshInterval: 30000,
        revalidateOnFocus: true,
        revalidateOnReconnect: true,
        dedupingInterval: 2000,
      }}
    >
      <Profile />
    </SWRConfig>
  );
}

// Mutation
async function updateUser(name: string) {
  // Optimistic update
  mutate('/api/user', { name }, false);
  
  // Actual API call
  await fetch('/api/user', { method: 'PATCH', body: JSON.stringify({ name }) });
  
  // Revalidate
  mutate('/api/user');
}
```

---

## 6. State Normalization Patterns

### 6.1 Normalizr for API Responses

```tsx
import { normalize, schema } from 'normalizr';

// Define schemas
const user = new schema.Entity('users');
const comment = new schema.Entity('comments', {
  author: user,
});
const article = new schema.Entity('articles', {
  author: user,
  comments: [comment],
});

// API response
const apiResponse = {
  id: '1',
  title: 'Article Title',
  author: { id: '123', name: 'John' },
  comments: [
    { id: 'c1', text: 'Great!', author: { id: '456', name: 'Jane' } },
  ],
};

// Normalize
const normalizedData = normalize(apiResponse, article);
// Result: { entities: { articles: {...}, users: {...}, comments: {...} }, result: '1' }

// Store in Redux/Zustand
store.setState({
  articles: normalizedData.entities.articles,
  users: normalizedData.entities.users,
  comments: normalizedData.entities.comments,
});
```

---

## 7. Time-Travel Debugging

### 7.1 Redux DevTools Integration

```tsx
// Redux DevTools setup
const store = configureStore({
  reducer: rootReducer,
  middleware: (getDefaultMiddleware) =>
    getDefaultMiddleware({
      serializableCheck: {
        ignoredActions: ['persist/PERSIST'],
      },
    }),
  devTools: process.env.NODE_ENV !== 'production',
});

// For Zustand
import { devtools } from 'zustand/middleware';

const useStore = create(
  devtools(
    (set) => ({
      // ... your state
    }),
    { name: 'MyStore', enabled: process.env.NODE_ENV !== 'production' }
  )
);
```

---

## 8. Best Practices Checklist

- [ ] **Separate Client and Server State**: Use TanStack Query/SWR for API data
- [ ] **Normalize Complex State**: Flatten nested structures, store by ID
- [ ] **Use Selectors**: Memoize derived state to prevent unnecessary re-renders
- [ ] **Colocate State**: Keep state as close to where it's used as possible
- [ ] **Avoid Prop Drilling**: Use context or stores for deeply nested data
- [ ] **Immutable Updates**: Always return new objects/arrays, never mutate
- [ ] **Type Safety**: Use TypeScript for all state definitions
- [ ] **Persist Strategically**: Only persist necessary state (user prefs, not UI)
- [ ] **Handle Loading/Error**: Always account for async state
- [ ] **Debuggable**: Enable DevTools integration for development

---

## Recommended Tools

| Tool | Purpose |
|------|---------|
| **Redux DevTools** | Time-travel debugging, state inspection |
| **Zustand** | Simple global state |
| **TanStack Query** | Server state management |
| **Jotai** | Atomic state for React |
| **Immer** | Immutable updates |
| **Normalizr** | API response normalization |
| **Reselect** | Memoized selectors (Redux) |

---

*Last updated: 2026-04-08*
