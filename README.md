# 🍓 Strawberry - Professional Audio Transcription

<div align="center">

![Version](https://img.shields.io/badge/version-1.0.0-red)
![License](https://img.shields.io/badge/license-MIT-green)
![Python](https://img.shields.io/badge/python-3.8+-blue)
![OpenAI](https://img.shields.io/badge/OpenAI-Whisper-orange)

**Beautiful, production-ready batch audio transcription powered by OpenAI Whisper**

[Features](#-features) • [Installation](#-installation) • [Usage](#-usage) • [Monetization](#-monetization)

</div>

---

## 🎯 What is Strawberry?

Strawberry is a professional-grade desktop application for transcribing multiple audio and video files using OpenAI's Whisper API. With a stunning modern interface and powerful batch processing capabilities, Strawberry makes transcription effortless.

### ✨ Why Strawberry?

- 🎨 **Beautiful UI** - Modern, intuitive interface with Strawberry theme
- ⚡ **Lightning Fast** - Batch process multiple files simultaneously
- 📝 **Multiple Formats** - Export to TXT, SRT, and VTT
- 🔒 **Secure** - Your files stay private, processed via OpenAI API
- 💾 **Smart Features** - History tracking, settings persistence, auto-open folders
- 🎯 **Production Ready** - Built for professionals, content creators, and businesses

---

## 🚀 Features

### Core Features

- ✅ **Batch Processing** - Process multiple audio/video files in one go
- ✅ **Multiple Output Formats** - TXT (plain text), SRT (subtitles), VTT (web subtitles)
- ✅ **File Support** - MP3, WAV, M4A, MP4, WebM, OGG
- ✅ **Progress Tracking** - Real-time progress bars and detailed logging
- ✅ **Error Resilience** - Individual file failures don't stop the batch
- ✅ **ZIP Export** - Download all outputs as a single archive

### Professional Features

- 📊 **Statistics Dashboard** - Track successful/failed transcriptions
- 📜 **History Tracking** - View past transcription sessions
- ⚙️ **Settings Panel** - Configure model, auto-open folders, and more
- 💾 **Smart Persistence** - Remembers your preferences and output directory
- 🎨 **Modern UI** - Card-based layout with Strawberry color scheme
- 🔔 **Welcome Screen** - First-run tutorial for new users

### Developer Features

- 🔧 **Configurable Models** - Switch between whisper-1 and gpt-4o-transcribe
- 📝 **Colored Logging** - Success, error, warning, and info messages
- 🎯 **File Validation** - Smart warnings for large files
- 🌐 **Cross-Platform** - Works on macOS, Windows, and Linux

---

## 🎨 Screenshots

### Main Interface
Beautiful, modern interface with card-based design and real-time statistics.

### Settings Panel
Customize your experience with model selection and auto-open features.

### History View
Track all your transcription sessions with detailed analytics.

---

## 📦 Installation

### Prerequisites

- **Python 3.8 or higher**
- **OpenAI API key** with Whisper access
- **Internet connection** for API calls

### Quick Start

1. **Clone or Download**
   ```bash
   cd "STT own tool"
   ```

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure API Key**
   
   Create a `.env` file (copy from `env_example.txt`):
   ```bash
   OPENAI_API_KEY=your_api_key_here
   ```

4. **Run Strawberry**
   ```bash
   python transcribe_files.py
   ```

---

## 🎯 Usage

### Basic Workflow

1. **Launch** Strawberry
2. **Add Files** - Click "➕ Add Files" to select audio/video files
3. **Choose Output** - Click "📁 Select Folder" for output location
4. **Start** - Hit "🚀 Start Transcription"
5. **Monitor** - Watch real-time progress and logs
6. **Export** - Download all files as ZIP when complete

### Output Files

For each input file `audio.mp3`, Strawberry creates:

- `audio.txt` - Plain text transcription
- `audio.srt` - SubRip subtitle format with timestamps
- `audio.vtt` - WebVTT subtitle format for web players

### Supported File Formats

| Type | Formats |
|------|---------|
| **Audio** | MP3, WAV, M4A, OGG, WebM |
| **Video** | MP4, WebM (audio extracted) |

---

## ⚙️ Configuration

### Environment Variables

Create a `.env` file in the project root:

```env
# Required: Your OpenAI API key
OPENAI_API_KEY=sk-...

# Optional: Override the default model
ASR_MODEL=whisper-1
# ASR_MODEL=gpt-4o-transcribe  # Advanced model (if available)
```

### Settings Panel

Access via ⚙️ Settings button:

- **Transcription Model** - Choose between whisper-1 or gpt-4o-transcribe
- **Auto-open Output** - Automatically open output folder when complete

### Configuration Files

Strawberry stores settings in `~/.strawberry/`:
- `config.json` - User preferences
- `history.json` - Transcription history

---

## 💰 Pricing & Costs

### OpenAI API Costs

- **Rate:** ~$0.006 per minute of audio
- **Example:** 1 hour of audio = $0.36
- **100 files (1 hour each):** ~$36

### Cost Calculator

| Duration | Cost |
|----------|------|
| 10 minutes | $0.06 |
| 1 hour | $0.36 |
| 10 hours | $3.60 |
| 100 hours | $36.00 |

💡 **Tip:** Monitor usage at [OpenAI Usage Dashboard](https://platform.openai.com/usage)

---

## 🔧 Advanced Usage

### Handling Large Files

Files over 100MB will trigger a warning. For very large files:

**Option 1: Split with FFmpeg**
```bash
# Split into 10-minute chunks
ffmpeg -i large_file.mp3 -f segment -segment_time 600 -c copy output_%03d.mp3
```

**Option 2: Process Individually**
Process large files one at a time for better reliability.

### Batch Processing Tips

1. **Organize Files** - Group similar content together
2. **Check Sizes** - Larger files take longer
3. **Monitor Progress** - Watch the Activity Log for issues
4. **Save History** - Check 📊 History for past sessions

### Model Selection

- **whisper-1** (Default)
  - Fast processing
  - High accuracy
  - Best for most use cases

- **gpt-4o-transcribe** (Advanced)
  - Higher accuracy
  - Better punctuation
  - Requires specific API access

---

## 📊 Features Breakdown

### Statistics Dashboard

Track real-time stats:
- 📊 **Total Files** - Files in current batch
- ✅ **Successful** - Successfully transcribed
- ❌ **Failed** - Files with errors

### History Tracking

View detailed history of all transcriptions:
- Timestamp of session
- Files processed
- Success/failure counts
- Processing duration

### Activity Log

Color-coded logging:
- 🔵 **Info** - General information
- ✅ **Success** - Completed transcriptions
- ⚠️ **Warning** - Warnings (large files, etc.)
- ❌ **Error** - Failed transcriptions

---

## 🐛 Troubleshooting

### Common Issues

#### "OPENAI_API_KEY not found"
**Solution:** Create `.env` file with your API key

#### "Failed to transcribe"
**Possible Causes:**
- Invalid API key
- Insufficient credits
- Network issues
- Corrupted audio file

**Solution:** Check OpenAI account and file integrity

#### Large File Timeouts
**Solution:** Split files into smaller chunks or process individually

#### GUI Not Responsive
**Note:** Processing happens in background - check Activity Log for progress

---

## 🎯 Use Cases

### Content Creators
- Transcribe YouTube videos for captions
- Generate podcast transcripts
- Create blog posts from videos

### Researchers
- Transcribe interviews
- Process focus groups
- Analyze recorded data

### Business Professionals
- Meeting transcriptions
- Interview documentation
- Presentation archives

### Media Companies
- Subtitle generation
- Content archival
- Accessibility compliance

### Educators
- Lecture transcriptions
- Course material creation
- Student accessibility

---

## 💰 Monetization

**Want to make money with Strawberry?** Check out the comprehensive [MONETIZATION_GUIDE.md](MONETIZATION_GUIDE.md) for strategies including:

- 🚀 **SaaS Model** - $5K-$50K/month potential
- 💻 **Desktop Licensing** - $2K-$10K/month
- 🔌 **API Service** - $5K-$100K/month
- 🏷️ **White-Label** - $50K-$500K/year
- 📋 **Transcription Service** - $3K-$30K/month

**Learn how to turn Strawberry into a profitable business →** [Read the Guide](MONETIZATION_GUIDE.md)

---

## 🛠️ Development

### Project Structure

```
STT own tool/
├── transcribe_files.py      # Main application
├── requirements.txt          # Python dependencies
├── env_example.txt          # Environment template
├── README.md                # This file
└── MONETIZATION_GUIDE.md    # Business guide
```

### Technologies Used

- **GUI:** tkinter (built-in Python)
- **API:** OpenAI Python SDK
- **Config:** python-dotenv
- **Progress:** tqdm (for future CLI)

### Contributing

Contributions welcome! Ideas:
- Drag-and-drop file support
- More export formats (JSON, CSV)
- Translation features
- Speaker diarization
- Custom vocabulary

---

## 📋 Requirements

### System Requirements

- **OS:** macOS, Windows 10+, Linux
- **Python:** 3.8 or higher
- **RAM:** 2GB minimum
- **Disk:** 100MB for app, plus storage for output files
- **Internet:** Required for API calls

### Python Packages

```
openai>=1.0.0
python-dotenv>=1.0.0
tqdm>=4.65.0
```

---

## 🔒 Privacy & Security

- **Local Processing:** Files uploaded directly to OpenAI
- **No Storage:** Strawberry doesn't store your audio files
- **Secure:** Uses HTTPS for all API calls
- **API Key:** Stored locally in `.env` file
- **OpenAI Policy:** See [OpenAI Privacy Policy](https://openai.com/privacy/)

---

## 📝 License

This project is open source and available under the MIT License.

---

## 🙏 Acknowledgments

- **OpenAI** - For the incredible Whisper API
- **Python Community** - For amazing libraries
- **You** - For using Strawberry!

---

## 📞 Support

### Documentation
- README (this file)
- [Monetization Guide](MONETIZATION_GUIDE.md)
- In-app Help (❓ button)

### Issues
- Check Activity Log for errors
- Verify API key and credits
- Ensure stable internet connection

### Community
- Share feedback and suggestions
- Report bugs
- Request features

---

## 🗺️ Roadmap

### Planned Features

- [ ] Drag-and-drop file support
- [ ] Parallel processing (multiple files at once)
- [ ] Speaker diarization
- [ ] Translation features
- [ ] Custom vocabulary/glossary
- [ ] CLI mode for automation
- [ ] Export to more formats (JSON, CSV)
- [ ] Integration with video editors

---

## 🎉 Get Started

Ready to transcribe? Let's go!

```bash
python transcribe_files.py
```

Made with ❤️ and 🍓

---

<div align="center">

**[⬆ Back to Top](#-strawberry---professional-audio-transcription)**

</div>