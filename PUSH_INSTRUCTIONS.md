# 🚀 Push to GitHub - Quick Instructions

## Option 1: Automated Script (Recommended)

Run this interactive script that handles everything:

```bash
./push_to_github.sh
```

The script will:
1. ✅ Check for sensitive files
2. ✅ Add and commit all files
3. ✅ Ask for your GitHub username
4. ✅ Guide you to create the repo
5. ✅ Push to GitHub

---

## Option 2: Manual Steps

### Step 1: Add and Commit Files

```bash
# Add all files
git add .

# Commit
git commit -m "🍓 Initial commit - Strawberry v1.0.0"
```

### Step 2: Create Repository on GitHub

1. Go to: **https://github.com/new**
2. **Repository name:** `strawberry-transcriber` (or your choice)
3. **Description:** `🍓 Beautiful batch audio transcription tool`
4. **Visibility:** Public (recommended)
5. **⚠️ DO NOT** check: Initialize with README
6. Click **"Create repository"**

### Step 3: Push to GitHub

Replace `YOUR_USERNAME` with your GitHub username:

```bash
# Add remote
git remote add origin https://github.com/YOUR_USERNAME/strawberry-transcriber.git

# Rename branch to main
git branch -M main

# Push
git push -u origin main
```

---

## 🔐 Authentication

When pushing, GitHub will ask for credentials:

### ⚠️ Password Authentication Removed!

GitHub no longer accepts passwords. Use a **Personal Access Token** instead:

1. **Create Token:**
   - Go to: https://github.com/settings/tokens
   - Click "Generate new token" → "Generate new token (classic)"
   - Give it a name: "Strawberry Transcriber"
   - Check: `repo` (Full control of private repositories)
   - Click "Generate token"
   - **COPY THE TOKEN** (you won't see it again!)

2. **When prompted:**
   - Username: `your_github_username`
   - Password: `paste_your_token_here` (the token you just copied)

### Alternative: Use SSH (More Secure)

If you prefer SSH:

```bash
# Use SSH URL instead
git remote add origin git@github.com:YOUR_USERNAME/strawberry-transcriber.git
git push -u origin main
```

---

## ✅ Verification

After pushing, verify:

```bash
# Check remote
git remote -v

# Check branch
git branch

# Visit your repo
# https://github.com/YOUR_USERNAME/strawberry-transcriber
```

---

## 🐛 Troubleshooting

### Issue: "Authentication failed"

**Solution:** Use Personal Access Token, not password
```bash
# Username: your_github_username
# Password: ghp_xxxxxxxxxxxxx (your token)
```

### Issue: "Repository not found"

**Solution:** Make sure you created the repo on GitHub first

### Issue: "Permission denied"

**Solution:** 
1. Check repository ownership
2. Use correct username
3. Verify token has `repo` permissions

### Issue: "Remote already exists"

**Solution:** Remove and re-add remote
```bash
git remote remove origin
git remote add origin https://github.com/YOUR_USERNAME/repo-name.git
```

---

## 📊 Your Git Configuration

Currently configured as:
- **Name:** Your Name
- **Email:** qnmateen@gmail.com

To change:
```bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

---

## 🎯 What Happens After Push

Once pushed successfully:

1. **Verify Upload:**
   - Visit your GitHub repository
   - Check all 14 files are there
   - Verify README displays correctly

2. **Create Release:**
   - Go to "Releases" → "Create a new release"
   - Tag: `v1.0.0`
   - Title: `🍓 Strawberry v1.0.0 - Initial Release`
   - Description: Copy from CHANGELOG.md

3. **Share:**
   - Reddit: r/Python, r/opensource, r/SideProject
   - Twitter/X with hashtags
   - LinkedIn post
   - Product Hunt launch

4. **Monitor:**
   - Enable GitHub Issues
   - Watch for stars and forks
   - Respond to questions

---

## 🔒 Security Reminder

Before pushing, verify:
```bash
# Should NOT show .env
git status

# Should NOT contain your key
cat env_example.txt

# Should show: .env
git check-ignore .env
```

**All checks passed!** ✅ Safe to push!

---

## 💡 Quick Commands

```bash
# Status
git status

# View commit history
git log --oneline

# Push updates later
git add .
git commit -m "Update: description"
git push

# Create branch for features
git checkout -b feature-name
git push -u origin feature-name
```

---

## 🎉 Ready to Push!

Choose your method:
- **Easy:** Run `./push_to_github.sh`
- **Manual:** Follow Option 2 above

Your code is ready and safe to upload! 🚀

---

**Need help?** Check GITHUB_SETUP.md for detailed instructions.
