# Strawberry - Audio Transcription Tool

A desktop application for batch transcribing audio and video files using OpenAI's Whisper API. Exports transcripts in multiple formats (TXT, SRT, VTT).

## Features

- Batch process multiple audio/video files
- Export to TXT, SRT, and VTT formats
- Modern GUI with progress tracking
- Statistics dashboard and history
- Configurable settings
- Support for MP3, WAV, M4A, MP4, WebM, OGG

## Installation

### Requirements

- Python 3.8+
- OpenAI API key

### Setup

1. Clone the repository
```bash
git clone https://github.com/qnmateen/strawberry-transcriber.git
cd strawberry-transcriber
```

2. Install dependencies
```bash
pip install -r requirements.txt
```

3. Configure your API key
```bash
cp env_example.txt .env
```
Then edit `.env` and add your OpenAI API key.

4. Run the application
```bash
python transcribe_files.py
```

## Usage

1. Launch the application
2. Click "Add Files" to select your audio/video files
3. Choose an output directory
4. Click "Start Transcription"
5. Wait for processing to complete
6. Find your transcripts in the output directory

## Output Formats

For each input file, the tool generates three files:

- **filename.txt** - Plain text transcript
- **filename.srt** - Subtitle file with timestamps
- **filename.vtt** - WebVTT format for web players

## Configuration

Edit the `.env` file to configure:

```
OPENAI_API_KEY=your_key_here
ASR_MODEL=whisper-1
```

Available models:
- `whisper-1` (default, recommended)
- `gpt-4o-transcribe` (if available in your plan)

## Costs

OpenAI charges approximately $0.006 per minute of audio:
- 10 minutes: $0.06
- 1 hour: $0.36
- 10 hours: $3.60

Monitor your usage at https://platform.openai.com/usage

## Troubleshooting

**"OPENAI_API_KEY not found"**
- Make sure you created a `.env` file with your API key

**"Failed to transcribe"**
- Check your API key is valid
- Verify you have sufficient credits
- Ensure stable internet connection

**Large files timing out**
- Split large files into smaller chunks using ffmpeg
- Process files individually instead of in batch

## Technical Details

Built with:
- Python + tkinter for GUI
- OpenAI Python SDK
- python-dotenv for configuration

Settings stored in `~/.strawberry/`

## License

MIT License - see LICENSE file for details

## Contributing

Contributions welcome. Some ideas:
- Drag and drop support
- Speaker diarization
- Translation features
- More export formats