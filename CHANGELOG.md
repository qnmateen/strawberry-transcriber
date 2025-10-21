# Changelog

All notable changes to Strawberry will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2025-10-21

### 🎉 Initial Release - "Strawberry"

#### Added
- 🎨 **Beautiful Modern UI** with Strawberry theme (strawberry red #FF4B6E)
- 📁 **Batch File Processing** - Process multiple audio/video files at once
- 📝 **Triple Output Format** - Generate TXT, SRT, and VTT for each file
- 📊 **Statistics Dashboard** - Real-time tracking of total, successful, and failed files
- 📜 **History Tracking** - View past transcription sessions with full analytics
- ⚙️ **Settings Panel** - Configure model selection and auto-open preferences
- 💾 **Smart Persistence** - Remembers output directory and user preferences
- 🎯 **Welcome Screen** - First-run tutorial for new users
- 📦 **ZIP Export** - Download all transcription files as single archive
- 🎨 **Color-Coded Logging** - Success (green), error (red), warning (orange), info (blue)
- 🔔 **Progress Tracking** - Real-time progress bar with file count
- ⚡ **Background Processing** - Non-blocking UI during transcription
- 🌐 **Cross-Platform** - Works on macOS, Windows, and Linux
- 🔒 **Secure Configuration** - Environment variable based API key management

#### Supported Formats
- **Audio:** MP3, WAV, M4A, OGG, WebM
- **Video:** MP4, WebM

#### Features
- OpenAI Whisper API integration (whisper-1 and gpt-4o-transcribe)
- Individual file error handling (batch doesn't fail if one file fails)
- Large file warnings (>100MB)
- Auto-open output folder option
- Detailed activity logging with timestamps
- Configuration stored in `~/.strawberry/`
- Session history with duration tracking
- Modern card-based UI layout
- Scrollable interface for all screen sizes
- Mouse wheel scrolling support

#### Documentation
- Comprehensive README with installation and usage
- Quick Start Guide for 5-minute setup
- Complete Monetization Guide with revenue models
- Changelog for version tracking
- MIT License

#### Business Features
- Production-ready codebase
- Monetization strategies included
- Ready for SaaS conversion
- API service foundation
- White-label ready

### Technical Details

**Dependencies:**
- Python 3.8+
- openai>=1.0.0
- python-dotenv>=1.0.0
- tqdm>=4.65.0
- tkinter (built-in)

**Architecture:**
- MVC-like pattern with separation of concerns
- ConfigManager for settings persistence
- AudioTranscriber for API interactions
- BatchTranscriberApp for UI and orchestration
- Threading for non-blocking processing

**Code Quality:**
- Type hints throughout
- Comprehensive docstrings
- Error handling at every level
- Clean, readable code structure
- No linter errors

---

## Future Releases

### [1.1.0] - Planned Features
- [ ] Drag-and-drop file support
- [ ] Parallel processing (configurable concurrency)
- [ ] Dark mode theme
- [ ] Export history as CSV
- [ ] Pause/resume functionality

### [1.2.0] - Planned Features
- [ ] Speaker diarization
- [ ] Translation support
- [ ] Custom vocabulary/glossary
- [ ] Batch rename outputs
- [ ] Export formats (JSON, CSV)

### [1.3.0] - Planned Features
- [ ] CLI mode for automation
- [ ] Watch folder for auto-processing
- [ ] Integration with cloud storage (S3, Dropbox, Google Drive)
- [ ] Webhook notifications
- [ ] API endpoint mode

### [2.0.0] - Web Version
- [ ] Full web-based SaaS application
- [ ] User authentication
- [ ] Team collaboration
- [ ] Payment integration
- [ ] Usage analytics
- [ ] RESTful API

---

## Version History

- **1.0.0** (2025-10-21) - Initial release with full feature set

---

[1.0.0]: https://github.com/yourusername/strawberry/releases/tag/v1.0.0
