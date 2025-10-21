#!/bin/bash
# 🍓 Strawberry - Complete GitHub Push Script

clear
echo "🍓 ================================================"
echo "   Strawberry - GitHub Push Helper"
echo "================================================"
echo ""

# Colors for output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

echo -e "${BLUE}Current Git Configuration:${NC}"
echo "Name:  $(git config --global user.name)"
echo "Email: $(git config --global user.email)"
echo ""

# Final safety check
echo -e "${YELLOW}🔒 Final Safety Check...${NC}"
if [ -f .env ]; then
    echo -e "${RED}❌ ERROR: .env file found! This should not be uploaded!${NC}"
    echo "Please delete .env file first: rm .env"
    exit 1
fi

if grep -q "sk-proj" env_example.txt 2>/dev/null; then
    echo -e "${RED}❌ ERROR: Real API key found in env_example.txt!${NC}"
    echo "Please replace with placeholder"
    exit 1
fi

echo -e "${GREEN}✅ No sensitive files found${NC}"
echo -e "${GREEN}✅ No API keys in env_example.txt${NC}"
echo ""

# Add all files
echo -e "${BLUE}📦 Adding files to git...${NC}"
git add .

# Show what will be committed
echo ""
echo -e "${BLUE}📋 Files to be committed:${NC}"
git status --short
echo ""

read -p "❓ Does everything look good? (y/n) " -n 1 -r
echo ""

if [[ ! $REPLY =~ ^[Yy]$ ]]; then
    echo -e "${RED}❌ Aborted${NC}"
    exit 1
fi

# Commit
echo ""
echo -e "${BLUE}💾 Creating commit...${NC}"
git commit -m "🍓 Initial commit - Strawberry v1.0.0

- Beautiful modern UI with Strawberry theme
- Batch audio/video transcription
- Export to TXT, SRT, and VTT formats
- Statistics dashboard and history tracking
- Settings panel with model selection
- Complete documentation and monetization guide
- Production-ready code"

echo ""
echo -e "${GREEN}✅ Local commit created!${NC}"
echo ""

# Get GitHub username
echo -e "${YELLOW}📝 GitHub Setup${NC}"
echo ""
read -p "Enter your GitHub username: " github_username

if [ -z "$github_username" ]; then
    echo -e "${RED}❌ Username required${NC}"
    exit 1
fi

# Repository name
default_repo="strawberry-transcriber"
read -p "Enter repository name (default: $default_repo): " repo_name
repo_name=${repo_name:-$default_repo}

echo ""
echo -e "${YELLOW}📌 Next Steps:${NC}"
echo ""
echo "1️⃣  Create a new repository on GitHub:"
echo "   👉 https://github.com/new"
echo ""
echo "2️⃣  Use these settings:"
echo "   Repository name: ${repo_name}"
echo "   Description: 🍓 Beautiful batch audio transcription tool"
echo "   Visibility: Public (recommended)"
echo "   ⚠️  DO NOT initialize with README, .gitignore, or license"
echo ""
echo "3️⃣  After creating the repo, press Enter to continue..."
read -p ""

echo ""
echo -e "${BLUE}🔗 Adding remote and pushing...${NC}"

# Add remote
git remote add origin "https://github.com/${github_username}/${repo_name}.git"

# Rename branch to main
git branch -M main

echo ""
echo -e "${YELLOW}🚀 Pushing to GitHub...${NC}"
echo ""
echo "You may be prompted for your GitHub credentials:"
echo "- Username: your GitHub username"
echo "- Password: use a Personal Access Token (not your password!)"
echo ""
echo "To create a token: https://github.com/settings/tokens"
echo ""

# Push to GitHub
git push -u origin main

if [ $? -eq 0 ]; then
    echo ""
    echo -e "${GREEN}================================================${NC}"
    echo -e "${GREEN}🎉 SUCCESS! Your code is now on GitHub!${NC}"
    echo -e "${GREEN}================================================${NC}"
    echo ""
    echo "🔗 Your repository:"
    echo "   https://github.com/${github_username}/${repo_name}"
    echo ""
    echo "🎯 Next steps:"
    echo "   1. Visit your repo and verify all files uploaded"
    echo "   2. Create a release (v1.0.0)"
    echo "   3. Share on social media"
    echo "   4. Start making money! 💰"
    echo ""
else
    echo ""
    echo -e "${RED}❌ Push failed${NC}"
    echo ""
    echo "Common issues:"
    echo "1. Authentication failed:"
    echo "   - Use Personal Access Token instead of password"
    echo "   - Create token: https://github.com/settings/tokens"
    echo ""
    echo "2. Repository doesn't exist:"
    echo "   - Make sure you created it on GitHub first"
    echo "   - Check the repository name is correct"
    echo ""
    echo "3. Try manual push:"
    echo "   git push -u origin main"
    echo ""
fi

