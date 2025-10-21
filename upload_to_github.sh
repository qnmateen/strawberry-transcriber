#!/bin/bash
# 🍓 Strawberry - GitHub Upload Script

echo "🍓 Strawberry GitHub Upload Script"
echo "=================================="
echo ""

# Check if git is initialized
if [ ! -d .git ]; then
    echo "❌ Git not initialized. Initializing now..."
    git init
    echo "✅ Git initialized!"
else
    echo "✅ Git already initialized"
fi

echo ""
echo "📋 Files to be committed:"
git status --short

echo ""
read -p "❓ Does everything look safe? (y/n) " -n 1 -r
echo ""

if [[ ! $REPLY =~ ^[Yy]$ ]]; then
    echo "❌ Aborted. Please review your files."
    exit 1
fi

echo ""
echo "📝 Adding files to git..."
git add .

echo ""
read -p "📝 Enter commit message (or press Enter for default): " commit_msg

if [ -z "$commit_msg" ]; then
    commit_msg="🍓 Initial commit - Strawberry v1.0.0"
fi

echo ""
echo "💾 Creating commit..."
git commit -m "$commit_msg"

echo ""
echo "✅ Local commit complete!"
echo ""
echo "📌 Next steps:"
echo "1. Create a new repository on GitHub: https://github.com/new"
echo "2. Name it: strawberry-transcriber (or your choice)"
echo "3. Don't initialize with README"
echo "4. Run these commands:"
echo ""
echo "   git remote add origin https://github.com/YOUR_USERNAME/strawberry-transcriber.git"
echo "   git branch -M main"
echo "   git push -u origin main"
echo ""
echo "🎉 Then your code will be live on GitHub!"
