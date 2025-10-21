# How to Push Changes to GitHub

## Quick Reference

Every time you make changes to your code:

```bash
# 1. Check what changed
git status

# 2. Add your changes
git add .

# 3. Commit with a message
git commit -m "Brief description of what you changed"

# 4. Push to GitHub
git push
```

## Detailed Steps

### 1. Check Status

See what files you've modified:
```bash
git status
```

This shows:
- Modified files in red
- Files ready to commit in green

### 2. Stage Changes

Add all changes:
```bash
git add .
```

Or add specific files:
```bash
git add filename.py
git add another_file.txt
```

### 3. Commit Changes

Save your changes with a descriptive message:
```bash
git commit -m "Add new feature"
git commit -m "Fix bug in transcription"
git commit -m "Update README"
```

### 4. Push to GitHub

Upload your commits:
```bash
git push
```

If this is your first push on a new branch:
```bash
git push -u origin main
```

## Common Workflows

### After editing code:
```bash
git add .
git commit -m "Update transcription logic"
git push
```

### After fixing a bug:
```bash
git add .
git commit -m "Fix error handling for large files"
git push
```

### After updating documentation:
```bash
git add README.md
git commit -m "Update installation instructions"
git push
```

## Useful Commands

### View commit history
```bash
git log
git log --oneline
```

### See what changed in a file
```bash
git diff filename.py
```

### Undo uncommitted changes
```bash
git checkout -- filename.py
```

### Undo last commit (keep changes)
```bash
git reset --soft HEAD~1
```

## Tips

1. Commit often with clear messages
2. Pull before you push: `git pull`
3. Check status before committing: `git status`
4. Write meaningful commit messages

## Example Session

```bash
# Made some changes to code
vim transcribe_files.py

# Check what changed
git status

# Stage changes
git add transcribe_files.py

# Commit
git commit -m "Add progress indicator for large files"

# Push to GitHub
git push

# Done!
```

## Authentication

If using SSH (recommended):
- No password needed after initial setup
- Your SSH key handles authentication

If using HTTPS:
- Use Personal Access Token, not password
- Create token at: https://github.com/settings/tokens

## Troubleshooting

**"Permission denied"**
- Check your SSH key is added to GitHub
- Run: `ssh -T git@github.com` to test

**"Nothing to commit"**
- No changes were made
- Or you forgot to stage files with `git add`

**"Push rejected"**
- Someone else pushed changes
- Pull first: `git pull`, then push again

**"Merge conflict"**
- Edit conflicted files
- Remove conflict markers (<<<<, ====, >>>>)
- Add and commit the resolved files
