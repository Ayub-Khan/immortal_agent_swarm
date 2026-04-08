---
name: git-workflow
description: |
  Advanced Git workflows including branching strategies, merging, rebasing,
  conflict resolution, and commit management.
  
  Use when: Creating branching strategy, Resolving merge conflicts, Rebasing branches, Cleaning git history, Code review workflow.
---


# Git Workflow

Advanced Git workflows including branching strategies (GitFlow, GitHub Flow, trunk-based), merging, rebasing, conflict resolution, and commit management.

## Overview

This skill provides comprehensive guidance for advanced Git workflows. It covers industry-standard branching strategies, best practices for merging and rebasing, conflict resolution techniques, and commit message standards to maintain a clean, readable project history.

## When to Use

- Setting up a branching strategy for a new project
- Resolving complex merge conflicts
- Rebasing feature branches to keep history clean
- Squashing commits before merging
- Rewriting history safely
- Establishing commit message conventions
- Setting up CI/CD integration with Git workflows
- Recovering from Git disasters

## Branching Strategies

### GitFlow

Best for: Projects with scheduled releases, multiple versions in production.

```
feature/* → develop → release/* → master (tag)
                    ↘ hotfix/* ↗
```

**Branch Types:**

| Branch | Purpose | Lifetime |
|--------|---------|----------|
| `master` | Production releases | Permanent |
| `develop` | Integration branch | Permanent |
| `feature/*` | New features | Temporary |
| `release/*` | Release preparation | Temporary |
| `hotfix/*` | Emergency production fixes | Temporary |

**Commands:**

```bash
# Start feature
git checkout -b feature/user-authentication develop

# Complete feature
git checkout develop
git merge --no-ff feature/user-authentication
git branch -d feature/user-authentication

# Start release
git checkout -b release/1.2.0 develop

# Complete release
git checkout master
git merge --no-ff release/1.2.0
git tag -a v1.2.0
git checkout develop
git merge --no-ff release/1.2.0
git branch -d release/1.2.0

# Hotfix
git checkout -b hotfix/1.2.1 master
# ... fix ...
git checkout master
git merge --no-ff hotfix/1.2.1
git tag -a v1.2.1
git checkout develop
git merge --no-ff hotfix/1.2.1
git branch -d hotfix/1.2.1
```

### GitHub Flow

Best for: Web applications, continuous deployment, smaller teams.

```
feature/* → main (via PR)
```

**Rules:**
1. `main` is always deployable
2. Create feature branches from `main`
3. Open pull request for any change
4. Merge only after review and CI pass
5. Deploy immediately after merge

**Commands:**

```bash
# Start feature
git checkout -b feature/api-endpoint main

# Push and create PR
git push -u origin feature/api-endpoint
# ... create PR via UI ...

# After PR approval, squash merge
git checkout main
git pull origin main
git merge --squash feature/api-endpoint
git commit -m "feat(api): add new endpoint for user data"
git push origin main
git branch -d feature/api-endpoint
git push origin --delete feature/api-endpoint
```

### Trunk-Based Development

Best for: CI/CD mature teams, microservices, frequent releases.

```
short-lived branches → trunk (main/master)
```

**Rules:**
1. Single long-lived branch (`trunk`/`main`)
2. Feature branches live < 1 day
3. Feature flags for incomplete features
4. Continuous integration
5. Automated testing gates

**Commands:**

```bash
# Quick feature (same day)
git checkout -b fix-typo main
# ... small change ...
git commit -am "docs: fix typo in README"
git checkout main
git pull origin main
git rebase main fix-typo
git merge fix-typo
git push origin main
git branch -d fix-typo

# Larger feature with feature flags
# Commit to trunk with flag disabled
```

## Strategy Selection Guide

| Factor | GitFlow | GitHub Flow | Trunk-Based |
|--------|---------|-------------|-------------|
| Team Size | 5+ | 2-10 | 3-20 |
| Release Cycle | Weekly/Monthly | Daily | Multiple/day |
| CI/CD Maturity | Low-Medium | Medium | High |
| Multiple Prod Versions | Yes | No | No |
| Open Source | Good | Excellent | Good |

## Merge vs Rebase

### When to Merge

- Preserving complete history is important
- Long-running feature branches
- Multiple contributors on same branch
- Need to understand context of parallel work

```bash
# Standard merge
git checkout main
git merge feature-branch

# No-fast-forward (creates merge commit)
git merge --no-ff feature-branch

# Squash merge (single commit)
git merge --squash feature-branch
git commit -m "feat: implement feature X"
```

### When to Rebase

- Keeping linear history
- Cleaning up local commits before push
- Integrating latest changes from main
- Preparing feature branch for PR

```bash
# Rebase feature onto latest main
git checkout feature-branch
git fetch origin
git rebase origin/main

# Interactive rebase (cleanup commits)
git rebase -i HEAD~5

# Rebase with autosquash
git rebase -i --autosquash origin/main
```

### Golden Rules

1. **Never rebase public branches** (main, develop)
2. **Never rebase after push** (unless force push is safe)
3. **Communicate before force push** to shared branches
4. **Use merge for long-lived branches**, rebase for short-lived

## Conflict Resolution

### Prevention Strategies

1. **Pull frequently** from upstream branches
2. **Keep branches short-lived** (< 3 days ideally)
3. **Coordinate with team** on file changes
4. **Use feature flags** instead of long branches
5. **Modularize code** to reduce touch points

### Resolution Workflow

```bash
# During merge
git merge feature-branch
# CONFLICT messages appear

# Check conflict status
git status

# See conflict details
git diff

# Resolve in editor, then
git add <resolved-files>
git commit -m "Merge feature-branch, resolve conflicts"
```

### During Rebase

```bash
# During rebase
git rebase main
# CONFLICT messages appear

# Fix conflicts
git add <resolved-files>
git rebase --continue

# Or abort if stuck
git rebase --abort
```

### Conflict Markers

```
<<<<<<< HEAD
Code from current branch
=======
Code from merging branch
>>>>>>> feature-branch
```

**Resolution Steps:**
1. Open file in editor
2. Find all `<<<<<<<` markers
3. Decide which code to keep (or combine)
4. Remove all marker lines
5. Save and stage

### Merge Tools

**Configure tool:**
```bash
git config --global merge.tool vimdiff
git config --global merge.tool vscode
git config --global mergetool.vscode.cmd "code --wait $MERGED"
```

**Launch tool:**
```bash
git mergetool
```

## Commit Message Standards

### Conventional Commits

```
<type>(<scope>): <subject>

<body>

<footer>
```

**Types:**

| Type | Description |
|------|-------------|
| `feat` | New feature |
| `fix` | Bug fix |
| `docs` | Documentation only |
| `style` | Formatting, no code change |
| `refactor` | Code restructuring |
| `perf` | Performance improvement |
| `test` | Adding/updating tests |
| `chore` | Build/process changes |
| `ci` | CI/CD changes |
| `build` | Build system changes |

**Examples:**

```
feat(auth): implement JWT token refresh

Add automatic token refresh mechanism when access token
expires. Refresh tokens are rotated for security.

Closes #123
```

```
fix(api): handle null response from payment gateway

Prevent 500 error when Stripe returns unexpected
null value in charge response.

Fixes #456
```

### Best Practices

1. **Use imperative mood**: "Add feature" not "Added feature"
2. **50 chars or less for subject**
3. **Capitalize subject line**
4. **No period at end of subject**
5. **Separate subject from body with blank line**
6. **Wrap body at 72 characters**
7. **Reference issues**: "Fixes #123", "Closes #456"

## History Rewriting

### Safe Rewriting (Before Push)

```bash
# Amend last commit
git commit --amend

# Amend without changing message
git commit --amend --no-edit

# Interactive rebase last 5 commits
git rebase -i HEAD~5

# Commands in interactive rebase:
# p, pick = use commit
# r, reword = use, edit message
# e, edit = use, stop to amend
# s, squash = meld into previous
# f, fixup = squash, discard message
# d, drop = remove commit
```

### After Push (Requires Force)

```bash
# Safer force push (checks remote first)
git push --force-with-lease

# Only if lease fails unexpectedly
git push --force
```

⚠️ **Only force push to feature branches you own!**

### Squashing Commits

**Method 1: Soft Reset (Cleanest)**
```bash
# Squash last 3 commits
git reset --soft HEAD~3
git commit -m "feat(feature): implement complete feature"
```

**Method 2: Interactive Rebase**
```bash
git rebase -i HEAD~3
# Change "pick" to "squash" for commits to combine
```

## Pull Request Workflow

### Creating a PR

```bash
# Push branch
git push -u origin feature-branch

# Open PR (CLI with gh)
gh pr create --title "feat: add user auth" --body "Implements #123"
```

### PR Best Practices

1. **Keep PRs small** (< 400 lines changed)
2. **One logical change per PR**
3. **Reference issues** in description
4. **Add screenshots** for UI changes
5. **Ensure CI passes** before requesting review
6. **Respond to feedback promptly**

### Merging PRs

**Squash and Merge:**
- Best for: Feature branches with many small commits
- Result: Single commit on main

**Create Merge Commit:**
- Best for: Long-running branches, preserving history
- Result: Merge commit + all feature commits

**Rebase and Merge:**
- Best for: Clean linear history
- Result: Feature commits replayed on main

## Recovery Commands

### Undo Last Commit (Keep Changes)

```bash
git reset --soft HEAD~1
```

### Undo Last Commit (Discard Changes)

```bash
git reset --hard HEAD~1
```

### Recover Deleted Branch

```bash
# Find dangling commits
git reflog

# Recover branch
git checkout -b recovered-branch HEAD@{2}
```

### Unstage Files

```bash
git restore --staged <file>
# or
git reset HEAD <file>
```

### Discard Local Changes

```bash
git restore <file>
# or
git checkout -- <file>
```

## Useful Aliases

```bash
# Add to ~/.gitconfig
git config --global alias.co checkout
git config --global alias.br branch
git config --global alias.ci commit
git config --global alias.st status
git config --global alias.lg "log --oneline --graph --decorate"
git config --global alias.unstage "restore --staged"
git config --global alias.last "log -1 HEAD"
git config --global alias.visual "!gitk"
```

## Best Practices

1. **Commit early, commit often** locally
2. **Write meaningful commit messages**
3. **Use branches for all work**
4. **Keep branches focused and short-lived**
5. **Pull before push** to avoid conflicts
6. **Review before merging** to main
7. **Tag releases** for version tracking
8. **Use force-with-lease** not force
9. **Clean up merged branches**
10. **Use .gitignore** for generated files

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Merge conflicts | Use merge tool, communicate with team |
| Rebase stuck in loop | `git rebase --abort` and restart |
| Accidental commit to main | `git reset --soft HEAD~1 && git stash && git checkout -b feature` |
| Pushed sensitive data | Use `git filter-repo` or BFG to remove |
| Large files in history | Use `git lfs` going forward |
| Detached HEAD state | `git checkout -b new-branch` to save work |
| Forgot to branch | `git stash && git checkout -b feature && git stash pop` |

## Tools and Integration

### Recommended Tools

- **CLI**: `git`, `gh` (GitHub CLI), `glab` (GitLab CLI)
- **GUI**: Sourcetree, GitKraken, GitHub Desktop
- **IDE**: VS Code, IntelliJ built-in Git tools
- **Hooks**: husky, lint-staged for pre-commit checks

### CI/CD Integration

```yaml
# Example GitHub Actions workflow
name: CI
on: [pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Run tests
        run: npm test
      - name: Lint commits
        run: npx commitlint --from HEAD~5
```

---

*Last updated: 2026-04-08*
