# Strawberry

A desktop app for batch transcribing audio and video files with OpenAI's transcription API, exporting each file to TXT, SRT, and VTT.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)
![OpenAI Whisper](https://img.shields.io/badge/OpenAI-Whisper-412991?style=flat-square)

Strawberry is a Tkinter GUI that sends your local audio and video files to OpenAI's transcription API and writes plain-text, SubRip, and WebVTT transcripts for each one. You select files, pick an output folder, and it processes the batch while showing progress and a running log.

## Features

- Batch process multiple audio and video files in one run
- Write three outputs per file: TXT, SRT, and VTT
- Progress bar and color-coded activity log
- Live counters for total, successful, and failed files
- Package all outputs into a timestamped ZIP with one click
- Local history of past runs (kept to the last 50 entries)
- Settings for transcription model and auto-opening the output folder after completion
- Cross-platform: opens the output folder on macOS, Windows, and Linux

## Requirements

- Python 3.8 or newer with Tkinter (bundled with most Python installs)
- An OpenAI API key with access to a transcription model
- An internet connection (transcription runs through OpenAI's API, not locally)

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/qnmateen/strawberry-transcriber.git
   cd strawberry-transcriber
   ```

2. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Create a `.env` file from the example and add your key:

   ```bash
   cp env_example.txt .env
   ```

   Then edit `.env` and set `OPENAI_API_KEY`. You can optionally set `ASR_MODEL` to choose the model (defaults to `whisper-1`).

## Usage

Launch the app:

```bash
python transcribe_files.py
```

Then, in the window:

1. Click "Add Files" and select one or more audio or video files.
2. Click "Select Folder" to choose where transcripts are written.
3. Click "Start Transcription" and watch the progress bar and log.
4. When it finishes, find the TXT, SRT, and VTT files in your output folder, or click "Download All as ZIP" to bundle them.

If `OPENAI_API_KEY` is missing, the app shows a configuration error on startup and exits.

## Supported input formats

MP3, WAV, M4A, MP4, WebM, and OGG.

## Output formats

For each input file, Strawberry writes three files that share the input's base name:

- `.txt`: plain-text transcript
- `.srt`: SubRip subtitles with timestamps
- `.vtt`: WebVTT subtitles for web players

Timestamps in the SRT and VTT files come from the API's segment data. If a response has no segments, the text is written as a single fallback cue.

## Configuration

Settings live in `~/.strawberry/` as `config.json` (preferences) and `history.json` (run history). Environment variables are read from `.env`:

```
OPENAI_API_KEY=your_key_here
ASR_MODEL=whisper-1
```

The model can also be changed from the in-app Settings dialog, which offers `whisper-1` and `gpt-4o-transcribe`.

## Notes and limitations

- Transcription is not local. Files are uploaded to OpenAI's API, and normal API usage charges apply.
- The app warns in the console when an input file is larger than 100 MB. Very large files can be slow or may hit API limits; splitting them beforehand can help.
- Whether a given model is available depends on your OpenAI plan.
- The interface is a single-window Tkinter app with no command-line options beyond launching the script.

## License

Released under the MIT License. See the [LICENSE](LICENSE) file for details.
