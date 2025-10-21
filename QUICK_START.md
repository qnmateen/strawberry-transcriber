# 🍓 Strawberry - Quick Start Guide

Get up and running in 5 minutes!

## ⚡ Quick Setup

### 1. Install Python Packages

```bash
pip install -r requirements.txt
```

### 2. Set Up Your API Key

1. Get your OpenAI API key from: https://platform.openai.com/api-keys
2. Copy `env_example.txt` to `.env`
3. Add your API key to `.env`:

```env
OPENAI_API_KEY=sk-your-key-here
```

### 3. Launch Strawberry

```bash
python transcribe_files.py
```

## 🎯 First Transcription

1. **Click "➕ Add Files"** - Select your audio/video files
2. **Click "📁 Select Folder"** - Choose where to save outputs
3. **Click "🚀 Start Transcription"** - Watch the magic happen!
4. **Click "📦 Download All as ZIP"** - Get all your files in one archive

## 📝 Output Files

For each input file, you'll get:
- **`.txt`** - Plain text transcript
- **`.srt`** - Subtitle file for videos
- **`.vtt`** - Web-compatible subtitle format

## 💰 Cost Estimate

- ~$0.006 per minute of audio
- 1 hour = $0.36
- 10 hours = $3.60

Check your usage: https://platform.openai.com/usage

## 🎨 Tips

- **Large files?** Strawberry will warn you (>100MB)
- **Batch processing?** Add multiple files at once!
- **Check history?** Click 📊 History to see past sessions
- **Customize settings?** Click ⚙️ Settings

## 🐛 Issues?

- **No API key?** Make sure `.env` file exists with your key
- **Transcription failed?** Check your OpenAI credits
- **App not responding?** Check the Activity Log - processing happens in background

## 🚀 Next Steps

- Explore the [Full README](README.md) for advanced features
- Check out [MONETIZATION_GUIDE.md](MONETIZATION_GUIDE.md) to make money!
- Customize settings to your workflow

---

**Need help?** Check the built-in Help (❓ button) or read the full documentation.

Happy transcribing! 🍓
