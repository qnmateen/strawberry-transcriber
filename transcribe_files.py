#!/usr/bin/env python3
"""
🍓 Strawberry - Professional Batch Audio Transcriber
A beautiful, production-ready GUI application for transcribing multiple audio/video files
using OpenAI's Whisper API. Produces .txt, .srt, and .vtt output files for each input.

Version: 1.0.0
"""

import os
import sys
import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import threading
import time
from pathlib import Path
from typing import List, Dict, Optional, Tuple
import zipfile
import io
import json
from datetime import datetime

# Third-party imports
from openai import OpenAI
from tqdm import tqdm
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Application metadata
APP_NAME = "Strawberry"
APP_VERSION = "1.0.0"
APP_TAGLINE = "Professional Audio Transcription"

# Supported file extensions
SUPPORTED_EXTENSIONS = ['.mp3', '.wav', '.m4a', '.mp4', '.webm', '.ogg']
MAX_FILE_SIZE_MB = 100  # Warning threshold for large files

# Modern color scheme - Strawberry theme
COLORS = {
    'primary': '#FF4B6E',      # Strawberry red
    'primary_dark': '#E63950',  # Darker strawberry
    'primary_light': '#FF7B92', # Light strawberry
    'secondary': '#2C3E50',     # Dark blue-grey
    'accent': '#27AE60',        # Success green
    'warning': '#F39C12',       # Warning orange
    'danger': '#E74C3C',        # Error red
    'bg_main': '#F8F9FA',       # Light background
    'bg_card': '#FFFFFF',       # Card background
    'text_primary': '#2C3E50',  # Primary text
    'text_secondary': '#7F8C8D', # Secondary text
    'border': '#E0E0E0',        # Border color
}

# Configuration directory
CONFIG_DIR = Path.home() / '.strawberry'
CONFIG_FILE = CONFIG_DIR / 'config.json'
HISTORY_FILE = CONFIG_DIR / 'history.json'


class AudioTranscriber:
    """Main transcriber class handling OpenAI API interactions."""
    
    def __init__(self):
        self.client = None
        self.model = os.getenv('ASR_MODEL', 'whisper-1')
        self._initialize_client()
    
    def _initialize_client(self):
        """Initialize OpenAI client with API key."""
        api_key = os.getenv('OPENAI_API_KEY')
        if not api_key:
            raise ValueError("OPENAI_API_KEY not found in environment variables")
        
        self.client = OpenAI(api_key=api_key)
    
    def transcribe_file(self, file_path: str, progress_callback=None) -> Dict[str, str]:
        """
        Transcribe a single audio/video file and return all three formats.
        
        Args:
            file_path: Path to the audio/video file
            progress_callback: Optional callback for progress updates
            
        Returns:
            Dictionary with 'txt', 'srt', and 'vtt' keys containing formatted text
        """
        try:
            if progress_callback:
                progress_callback(f"Transcribing {Path(file_path).name}...")
            
            # Check file size and warn if large
            file_size_mb = os.path.getsize(file_path) / (1024 * 1024)
            if file_size_mb > MAX_FILE_SIZE_MB:
                print(f"Warning: {Path(file_path).name} is {file_size_mb:.1f}MB - this may take a while")
            
            # Transcribe using OpenAI API
            with open(file_path, 'rb') as audio_file:
                transcript = self.client.audio.transcriptions.create(
                    model=self.model,
                    file=audio_file,
                    response_format="verbose_json",
                    timestamp_granularities=["segment"]
                )
            
            if progress_callback:
                progress_callback(f"Processing {Path(file_path).name}...")
            
            # Generate all three output formats
            return self._generate_formats(transcript)
            
        except Exception as e:
            raise Exception(f"Failed to transcribe {Path(file_path).name}: {str(e)}")
    
    def _generate_formats(self, transcript) -> Dict[str, str]:
        """Generate TXT, SRT, and VTT formats from transcript."""
        text = transcript.text
        segments = getattr(transcript, 'segments', [])
        
        # Plain text
        txt_content = text
        
        # SRT format
        srt_content = ""
        if segments:
            for i, segment in enumerate(segments, 1):
                start_time = self._format_timestamp(segment.start)
                end_time = self._format_timestamp(segment.end)
                srt_content += f"{i}\n{start_time} --> {end_time}\n{segment.text.strip()}\n\n"
        else:
            # Fallback if no segments
            srt_content = f"1\n00:00:00,000 --> 00:00:01,000\n{text}\n"
        
        # VTT format
        vtt_content = "WEBVTT\n\n"
        if segments:
            for segment in segments:
                start_time = self._format_timestamp_vtt(segment.start)
                end_time = self._format_timestamp_vtt(segment.end)
                vtt_content += f"{start_time} --> {end_time}\n{segment.text.strip()}\n\n"
        else:
            # Fallback if no segments
            vtt_content += f"00:00:00.000 --> 00:00:01.000\n{text}\n"
        
        return {
            'txt': txt_content,
            'srt': srt_content,
            'vtt': vtt_content
        }
    
    def _format_timestamp(self, seconds: float) -> str:
        """Format timestamp for SRT format (HH:MM:SS,mmm)."""
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        secs = int(seconds % 60)
        millisecs = int((seconds % 1) * 1000)
        return f"{hours:02d}:{minutes:02d}:{secs:02d},{millisecs:03d}"
    
    def _format_timestamp_vtt(self, seconds: float) -> str:
        """Format timestamp for VTT format (HH:MM:SS.mmm)."""
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        segs = seconds % 60
        return f"{hours:02d}:{minutes:02d}:{segs:06.3f}"


class ConfigManager:
    """Manage application configuration and history."""
    
    def __init__(self):
        CONFIG_DIR.mkdir(exist_ok=True)
        self.config = self.load_config()
        self.history = self.load_history()
    
    def load_config(self) -> dict:
        """Load configuration from file."""
        if CONFIG_FILE.exists():
            try:
                with open(CONFIG_FILE, 'r') as f:
                    return json.load(f)
            except:
                pass
        return {
            'last_output_dir': '',
            'theme': 'light',
            'auto_open_output': False,
            'model': 'whisper-1'
        }
    
    def save_config(self):
        """Save configuration to file."""
        with open(CONFIG_FILE, 'w') as f:
            json.dump(self.config, f, indent=2)
    
    def load_history(self) -> list:
        """Load transcription history."""
        if HISTORY_FILE.exists():
            try:
                with open(HISTORY_FILE, 'r') as f:
                    return json.load(f)
            except:
                pass
        return []
    
    def save_history(self):
        """Save transcription history."""
        # Keep only last 50 entries
        self.history = self.history[-50:]
        with open(HISTORY_FILE, 'w') as f:
            json.dump(self.history, f, indent=2)
    
    def add_history_entry(self, files_processed: int, duration: float, success: int, failed: int):
        """Add entry to history."""
        self.history.append({
            'timestamp': datetime.now().isoformat(),
            'files_processed': files_processed,
            'duration_seconds': duration,
            'successful': success,
            'failed': failed
        })
        self.save_history()


class BatchTranscriberApp:
    """Main GUI application for batch audio transcription."""
    
    def __init__(self, root):
        self.root = root
        self.root.title(f"🍓 {APP_NAME} - {APP_TAGLINE}")
        self.root.geometry("1000x700")
        self.root.minsize(900, 650)
        
        # Set window icon (if available)
        try:
            # You can add an icon file later
            pass
        except:
            pass
        
        # Initialize config manager
        self.config_manager = ConfigManager()
        
        # Initialize transcriber
        try:
            self.transcriber = AudioTranscriber()
        except ValueError as e:
            messagebox.showerror("Configuration Error", str(e))
            sys.exit(1)
        
        # File management
        self.selected_files = []
        self.output_dir = self.config_manager.config.get('last_output_dir', '')
        self.is_processing = False
        self.start_time = None
        self.successful_count = 0
        self.failed_count = 0
        
        # Apply modern styling
        self.setup_styles()
        self.setup_ui()
        
        # Show welcome message on first run
        if not self.config_manager.config.get('first_run_done'):
            self.show_welcome_dialog()
            self.config_manager.config['first_run_done'] = True
            self.config_manager.save_config()
    
    def setup_styles(self):
        """Set up modern styling for the application."""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure background
        self.root.configure(bg=COLORS['bg_main'])
        
        # Configure ttk styles
        style.configure('TFrame', background=COLORS['bg_main'])
        style.configure('Card.TFrame', background=COLORS['bg_card'], relief='flat')
        
        # Labels
        style.configure('TLabel', background=COLORS['bg_main'], 
                       foreground=COLORS['text_primary'], font=('SF Pro Display', 10))
        style.configure('Title.TLabel', font=('SF Pro Display', 24, 'bold'), 
                       foreground=COLORS['primary'])
        style.configure('Subtitle.TLabel', font=('SF Pro Display', 12), 
                       foreground=COLORS['text_secondary'])
        style.configure('Card.TLabel', background=COLORS['bg_card'])
        
        # Buttons
        style.configure('Primary.TButton', font=('SF Pro Display', 11, 'bold'),
                       background=COLORS['primary'], foreground='white', 
                       borderwidth=0, relief='flat', padding=(20, 10))
        style.map('Primary.TButton',
                 background=[('active', COLORS['primary_dark'])])
        
        style.configure('Secondary.TButton', font=('SF Pro Display', 10),
                       borderwidth=1, relief='solid', padding=(15, 8))
        
        # LabelFrame
        style.configure('Card.TLabelframe', background=COLORS['bg_card'], 
                       borderwidth=1, relief='solid')
        style.configure('Card.TLabelframe.Label', background=COLORS['bg_card'],
                       foreground=COLORS['text_primary'], font=('SF Pro Display', 11, 'bold'))
    
    def setup_ui(self):
        """Set up the modern user interface."""
        # Main container
        self.root.configure(bg=COLORS['bg_main'])
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        
        # Main scrollable frame
        main_canvas = tk.Canvas(self.root, bg=COLORS['bg_main'], highlightthickness=0)
        main_canvas.grid(row=0, column=0, sticky='nsew')
        
        scrollbar = ttk.Scrollbar(self.root, orient='vertical', command=main_canvas.yview)
        scrollbar.grid(row=0, column=1, sticky='ns')
        
        main_frame = ttk.Frame(main_canvas, style='TFrame', padding="20")
        main_canvas_frame = main_canvas.create_window((0, 0), window=main_frame, anchor='nw')
        
        def configure_scroll_region(event):
            main_canvas.configure(scrollregion=main_canvas.bbox('all'))
            main_canvas.itemconfig(main_canvas_frame, width=event.width)
        
        main_frame.bind('<Configure>', configure_scroll_region)
        main_canvas.bind('<Configure>', lambda e: main_canvas.itemconfig(main_canvas_frame, width=e.width))
        main_canvas.configure(yscrollcommand=scrollbar.set)
        
        # Enable mouse wheel scrolling
        def on_mousewheel(event):
            main_canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        main_canvas.bind_all("<MouseWheel>", on_mousewheel)
        
        main_frame.columnconfigure(0, weight=1)
        
        # ===== HEADER SECTION =====
        header_frame = ttk.Frame(main_frame, style='TFrame')
        header_frame.grid(row=0, column=0, sticky='ew', pady=(0, 30))
        header_frame.columnconfigure(0, weight=1)
        
        # Title with emoji
        title_frame = ttk.Frame(header_frame, style='TFrame')
        title_frame.grid(row=0, column=0, sticky='w')
        
        title_label = ttk.Label(title_frame, text=f"🍓 {APP_NAME}", 
                               style='Title.TLabel')
        title_label.grid(row=0, column=0, sticky='w')
        
        subtitle_label = ttk.Label(header_frame, text=APP_TAGLINE + f" • v{APP_VERSION}", 
                                  style='Subtitle.TLabel')
        subtitle_label.grid(row=1, column=0, sticky='w', pady=(5, 0))
        
        # Menu buttons
        menu_frame = ttk.Frame(header_frame, style='TFrame')
        menu_frame.grid(row=0, column=1, rowspan=2)
        
        ttk.Button(menu_frame, text="⚙️ Settings", style='Secondary.TButton',
                  command=self.show_settings).grid(row=0, column=0, padx=(0, 10))
        ttk.Button(menu_frame, text="📊 History", style='Secondary.TButton',
                  command=self.show_history).grid(row=0, column=1, padx=(0, 10))
        ttk.Button(menu_frame, text="❓ Help", style='Secondary.TButton',
                  command=self.show_help).grid(row=0, column=2)
        
        # ===== FILE SELECTION CARD =====
        file_card = ttk.LabelFrame(main_frame, text="📁 Select Audio/Video Files", 
                                   style='Card.TLabelframe', padding="20")
        file_card.grid(row=1, column=0, sticky='ew', pady=(0, 20))
        file_card.columnconfigure(0, weight=1)
        
        # Drag and drop hint
        hint_label = ttk.Label(file_card, 
                              text="Supported formats: MP3, WAV, M4A, MP4, WebM, OGG",
                              style='Card.TLabel', foreground=COLORS['text_secondary'])
        hint_label.grid(row=0, column=0, columnspan=3, pady=(0, 15))
        
        # Button row
        btn_row = ttk.Frame(file_card, style='Card.TFrame')
        btn_row.grid(row=1, column=0, columnspan=3, sticky='ew', pady=(0, 15))
        btn_row.columnconfigure(1, weight=1)
        
        ttk.Button(btn_row, text="➕ Add Files", style='Secondary.TButton',
                  command=self.select_files).grid(row=0, column=0, padx=(0, 10))
        
        self.file_count_label = ttk.Label(btn_row, text="No files selected", 
                                         style='Card.TLabel', font=('SF Pro Display', 11, 'bold'))
        self.file_count_label.grid(row=0, column=1, sticky='w', padx=10)
        
        ttk.Button(btn_row, text="🗑️ Clear All", style='Secondary.TButton',
                  command=self.clear_files).grid(row=0, column=2)
        
        # File list with modern styling
        list_frame = ttk.Frame(file_card, style='Card.TFrame')
        list_frame.grid(row=2, column=0, columnspan=3, sticky='ew')
        list_frame.columnconfigure(0, weight=1)
        
        self.file_listbox = tk.Listbox(list_frame, height=6, 
                                       bg=COLORS['bg_main'], 
                                       fg=COLORS['text_primary'],
                                       selectbackground=COLORS['primary_light'],
                                       selectforeground='white',
                                       font=('SF Pro Display', 10),
                                       borderwidth=1,
                                       relief='solid',
                                       highlightthickness=0)
        self.file_listbox.grid(row=0, column=0, sticky='ew')
        
        file_scrollbar = ttk.Scrollbar(list_frame, orient='vertical', 
                                      command=self.file_listbox.yview)
        file_scrollbar.grid(row=0, column=1, sticky='ns')
        self.file_listbox.configure(yscrollcommand=file_scrollbar.set)
        
        # ===== OUTPUT DIRECTORY CARD =====
        output_card = ttk.LabelFrame(main_frame, text="📂 Output Directory", 
                                    style='Card.TLabelframe', padding="20")
        output_card.grid(row=2, column=0, sticky='ew', pady=(0, 20))
        output_card.columnconfigure(1, weight=1)
        
        ttk.Button(output_card, text="📁 Select Folder", style='Secondary.TButton',
                  command=self.select_output_dir).grid(row=0, column=0, padx=(0, 15))
        
        self.output_label = ttk.Label(output_card, 
                                      text=self.output_dir if self.output_dir else "No directory selected",
                                      style='Card.TLabel', foreground=COLORS['text_secondary'])
        self.output_label.grid(row=0, column=1, sticky='w')
        
        # ===== STATS CARD =====
        stats_card = ttk.Frame(main_frame, style='Card.TFrame')
        stats_card.grid(row=3, column=0, sticky='ew', pady=(0, 20))
        stats_card.columnconfigure((0, 1, 2), weight=1)
        
        # Create stat boxes
        self.create_stat_box(stats_card, "📊 Total Files", "0", 0)
        self.create_stat_box(stats_card, "✅ Successful", "0", 1)
        self.create_stat_box(stats_card, "❌ Failed", "0", 2)
        
        # ===== PROGRESS CARD =====
        progress_card = ttk.LabelFrame(main_frame, text="⚡ Progress", 
                                      style='Card.TLabelframe', padding="20")
        progress_card.grid(row=4, column=0, sticky='ew', pady=(0, 20))
        progress_card.columnconfigure(0, weight=1)
        
        self.progress_var = tk.StringVar(value="Ready to transcribe")
        progress_label = ttk.Label(progress_card, textvariable=self.progress_var,
                                  style='Card.TLabel', font=('SF Pro Display', 11))
        progress_label.grid(row=0, column=0, sticky='w', pady=(0, 10))
        
        # Custom styled progress bar
        style = ttk.Style()
        style.configure("Strawberry.Horizontal.TProgressbar", 
                       troughcolor=COLORS['bg_main'],
                       background=COLORS['primary'],
                       borderwidth=0,
                       thickness=20)
        
        self.progress_bar = ttk.Progressbar(progress_card, 
                                           style="Strawberry.Horizontal.TProgressbar",
                                           mode='determinate')
        self.progress_bar.grid(row=1, column=0, sticky='ew')
        
        # ===== LOG CARD =====
        log_card = ttk.LabelFrame(main_frame, text="📝 Activity Log", 
                                 style='Card.TLabelframe', padding="20")
        log_card.grid(row=5, column=0, sticky='ew', pady=(0, 20))
        log_card.columnconfigure(0, weight=1)
        
        self.log_text = scrolledtext.ScrolledText(log_card, height=8,
                                                  bg=COLORS['bg_main'],
                                                  fg=COLORS['text_primary'],
                                                  font=('Consolas', 9),
                                                  borderwidth=1,
                                                  relief='solid',
                                                  wrap=tk.WORD)
        self.log_text.grid(row=0, column=0, sticky='ew')
        
        # Configure log text tags
        self.log_text.tag_config('success', foreground=COLORS['accent'])
        self.log_text.tag_config('error', foreground=COLORS['danger'])
        self.log_text.tag_config('warning', foreground=COLORS['warning'])
        self.log_text.tag_config('info', foreground=COLORS['text_secondary'])
        
        # ===== ACTION BUTTONS =====
        action_frame = ttk.Frame(main_frame, style='TFrame')
        action_frame.grid(row=6, column=0, pady=(0, 20))
        
        self.transcribe_button = ttk.Button(action_frame, text="🚀 Start Transcription",
                                           style='Primary.TButton',
                                           command=self.start_transcription)
        self.transcribe_button.grid(row=0, column=0, padx=(0, 15))
        
        self.download_button = ttk.Button(action_frame, text="📦 Download All as ZIP",
                                         style='Secondary.TButton',
                                         command=self.download_all, state=tk.DISABLED)
        self.download_button.grid(row=0, column=1, padx=(0, 15))
        
        ttk.Button(action_frame, text="🗑️ Clear Log", style='Secondary.TButton',
                  command=self.clear_log).grid(row=0, column=2)
        
        # Footer
        footer_label = ttk.Label(main_frame, 
                                text=f"Made with ❤️ • {APP_NAME} © 2025",
                                style='TLabel', foreground=COLORS['text_secondary'],
                                font=('SF Pro Display', 9))
        footer_label.grid(row=7, column=0, pady=(20, 0))
    
    def create_stat_box(self, parent, label_text, value, column):
        """Create a statistics display box."""
        box = ttk.Frame(parent, style='Card.TFrame', relief='solid', borderwidth=1)
        box.grid(row=0, column=column, padx=10, pady=10, sticky='ew')
        
        value_label = ttk.Label(box, text=value, style='Card.TLabel',
                               font=('SF Pro Display', 24, 'bold'),
                               foreground=COLORS['primary'])
        value_label.pack(pady=(15, 5))
        
        text_label = ttk.Label(box, text=label_text, style='Card.TLabel',
                              font=('SF Pro Display', 10),
                              foreground=COLORS['text_secondary'])
        text_label.pack(pady=(0, 15))
        
        # Store reference for updating
        if "Total" in label_text:
            self.stat_total = value_label
        elif "Successful" in label_text:
            self.stat_success = value_label
        elif "Failed" in label_text:
            self.stat_failed = value_label
    
    def show_welcome_dialog(self):
        """Show welcome dialog on first run."""
        welcome = tk.Toplevel(self.root)
        welcome.title(f"Welcome to {APP_NAME}!")
        welcome.geometry("500x400")
        welcome.configure(bg=COLORS['bg_card'])
        welcome.transient(self.root)
        welcome.grab_set()
        
        # Center the window
        welcome.update_idletasks()
        x = (welcome.winfo_screenwidth() // 2) - (500 // 2)
        y = (welcome.winfo_screenheight() // 2) - (400 // 2)
        welcome.geometry(f"500x400+{x}+{y}")
        
        content = ttk.Frame(welcome, style='TFrame', padding="30")
        content.pack(fill='both', expand=True)
        
        # Logo/Title
        ttk.Label(content, text="🍓", font=('Arial', 60)).pack(pady=(0, 10))
        ttk.Label(content, text=f"Welcome to {APP_NAME}!", 
                 style='Title.TLabel', font=('SF Pro Display', 20, 'bold')).pack()
        ttk.Label(content, text=APP_TAGLINE,
                 style='Subtitle.TLabel').pack(pady=(5, 20))
        
        # Features
        features_text = """
• Batch transcribe audio & video files
• Export to TXT, SRT, and VTT formats
• Fast processing with OpenAI Whisper
• Beautiful, modern interface
• Track your transcription history
        """
        ttk.Label(content, text=features_text, style='TLabel',
                 justify='left').pack(pady=(0, 20))
        
        ttk.Button(content, text="Get Started", style='Primary.TButton',
                  command=welcome.destroy).pack()
        
        self.root.wait_window(welcome)
    
    def show_settings(self):
        """Show settings dialog."""
        settings = tk.Toplevel(self.root)
        settings.title("Settings")
        settings.geometry("400x300")
        settings.configure(bg=COLORS['bg_card'])
        settings.transient(self.root)
        
        # Center window
        settings.update_idletasks()
        x = (settings.winfo_screenwidth() // 2) - (400 // 2)
        y = (settings.winfo_screenheight() // 2) - (300 // 2)
        settings.geometry(f"400x300+{x}+{y}")
        
        content = ttk.Frame(settings, style='TFrame', padding="20")
        content.pack(fill='both', expand=True)
        
        ttk.Label(content, text="⚙️ Settings", style='Title.TLabel',
                 font=('SF Pro Display', 18, 'bold')).pack(pady=(0, 20))
        
        # Model selection
        model_frame = ttk.Frame(content, style='TFrame')
        model_frame.pack(fill='x', pady=10)
        
        ttk.Label(model_frame, text="Transcription Model:", style='TLabel').pack(anchor='w')
        model_var = tk.StringVar(value=self.config_manager.config.get('model', 'whisper-1'))
        
        for model in ['whisper-1', 'gpt-4o-transcribe']:
            ttk.Radiobutton(model_frame, text=model, variable=model_var, value=model).pack(anchor='w')
        
        # Auto-open output
        auto_open_var = tk.BooleanVar(value=self.config_manager.config.get('auto_open_output', False))
        ttk.Checkbutton(content, text="Auto-open output folder after completion",
                       variable=auto_open_var).pack(anchor='w', pady=10)
        
        def save_settings():
            self.config_manager.config['model'] = model_var.get()
            self.config_manager.config['auto_open_output'] = auto_open_var.get()
            self.config_manager.save_config()
            self.transcriber.model = model_var.get()
            settings.destroy()
            messagebox.showinfo("Settings", "Settings saved successfully!")
        
        ttk.Button(content, text="Save", style='Primary.TButton',
                  command=save_settings).pack(pady=20)
    
    def show_history(self):
        """Show transcription history."""
        history = tk.Toplevel(self.root)
        history.title("Transcription History")
        history.geometry("600x400")
        history.configure(bg=COLORS['bg_card'])
        history.transient(self.root)
        
        content = ttk.Frame(history, style='TFrame', padding="20")
        content.pack(fill='both', expand=True)
        
        ttk.Label(content, text="📊 Transcription History", style='Title.TLabel',
                 font=('SF Pro Display', 18, 'bold')).pack(pady=(0, 20))
        
        # History list
        if not self.config_manager.history:
            ttk.Label(content, text="No transcription history yet.", 
                     style='Subtitle.TLabel').pack()
        else:
            history_text = scrolledtext.ScrolledText(content, height=15, width=70,
                                                     bg=COLORS['bg_main'],
                                                     font=('Consolas', 9))
            history_text.pack(fill='both', expand=True)
            
            for entry in reversed(self.config_manager.history):
                timestamp = datetime.fromisoformat(entry['timestamp']).strftime('%Y-%m-%d %H:%M:%S')
                duration = int(entry['duration_seconds'])
                history_text.insert('end', 
                    f"{timestamp} | Files: {entry['files_processed']} | "
                    f"Success: {entry['successful']} | Failed: {entry['failed']} | "
                    f"Time: {duration}s\n")
            
            history_text.config(state='disabled')
        
        ttk.Button(content, text="Close", style='Secondary.TButton',
                  command=history.destroy).pack(pady=10)
    
    def show_help(self):
        """Show help dialog."""
        help_win = tk.Toplevel(self.root)
        help_win.title("Help")
        help_win.geometry("500x400")
        help_win.configure(bg=COLORS['bg_card'])
        help_win.transient(self.root)
        
        content = ttk.Frame(help_win, style='TFrame', padding="20")
        content.pack(fill='both', expand=True)
        
        ttk.Label(content, text="❓ Help & Support", style='Title.TLabel',
                 font=('SF Pro Display', 18, 'bold')).pack(pady=(0, 20))
        
        help_text = f"""
{APP_NAME} - {APP_TAGLINE}
Version {APP_VERSION}

How to use:
1. Click "Add Files" to select audio/video files
2. Choose an output directory
3. Click "Start Transcription"
4. Wait for processing to complete
5. Download results as ZIP or find them in output folder

Supported Formats:
• Audio: MP3, WAV, M4A, OGG, WebM
• Video: MP4, WebM

Output Formats:
• TXT - Plain text transcription
• SRT - Subtitle format with timestamps
• VTT - WebVTT subtitle format

For support, visit our documentation or contact support.
"""
        
        help_label = ttk.Label(content, text=help_text, style='TLabel',
                              justify='left')
        help_label.pack(fill='both', expand=True)
        
        ttk.Button(content, text="Close", style='Secondary.TButton',
                  command=help_win.destroy).pack()
    
    def update_stats(self):
        """Update statistics display."""
        self.stat_total.config(text=str(len(self.selected_files)))
        self.stat_success.config(text=str(self.successful_count))
        self.stat_failed.config(text=str(self.failed_count))
    
    def select_files(self):
        """Open file dialog to select audio/video files."""
        filetypes = [
            ("Audio/Video files", "*.mp3 *.wav *.m4a *.mp4 *.webm *.ogg"),
            ("All files", "*.*")
        ]
        
        files = filedialog.askopenfilenames(
            title="Select Audio/Video Files",
            filetypes=filetypes
        )
        
        if files:
            self.selected_files.extend(files)
            self.update_file_list()
    
    def clear_files(self):
        """Clear all selected files."""
        self.selected_files.clear()
        self.update_file_list()
    
    def update_file_list(self):
        """Update the file listbox and count label."""
        self.file_listbox.delete(0, tk.END)
        for file_path in self.selected_files:
            filename = Path(file_path).name
            file_size = os.path.getsize(file_path) / (1024 * 1024)  # MB
            self.file_listbox.insert(tk.END, f"{filename} ({file_size:.1f} MB)")
        
        count = len(self.selected_files)
        if count == 0:
            self.file_count_label.config(text="No files selected")
        elif count == 1:
            self.file_count_label.config(text="1 file selected")
        else:
            self.file_count_label.config(text=f"{count} files selected")
        
        # Update stats
        self.update_stats()
        
        # Enable/disable transcribe button
        self.transcribe_button.config(state=tk.NORMAL if count > 0 and self.output_dir else tk.DISABLED)
    
    def select_output_dir(self):
        """Select output directory for transcribed files."""
        directory = filedialog.askdirectory(title="Select Output Directory")
        if directory:
            self.output_dir = directory
            self.output_label.config(text=directory)
            self.config_manager.config['last_output_dir'] = directory
            self.config_manager.save_config()
            self.update_file_list()
    
    def log_message(self, message: str, tag='info'):
        """Add message to log with color coding."""
        timestamp = datetime.now().strftime("%H:%M:%S")
        msg = f"[{timestamp}] {message}\n"
        self.log_text.insert(tk.END, msg, tag)
        self.log_text.see(tk.END)
        self.root.update_idletasks()
    
    def clear_log(self):
        """Clear the log text."""
        self.log_text.delete(1.0, tk.END)
    
    def start_transcription(self):
        """Start the transcription process in a separate thread."""
        if not self.selected_files or not self.output_dir:
            messagebox.showwarning("Missing Files", "Please select files and output directory")
            return
        
        if self.is_processing:
            messagebox.showinfo("Already Processing", "Transcription is already in progress")
            return
        
        # Start transcription in separate thread
        thread = threading.Thread(target=self._transcription_worker)
        thread.daemon = True
        thread.start()
    
    def _transcription_worker(self):
        """Worker thread for transcription process."""
        self.is_processing = True
        self.start_time = time.time()
        self.successful_count = 0
        self.failed_count = 0
        
        self.transcribe_button.config(state=tk.DISABLED)
        self.download_button.config(state=tk.DISABLED)
        
        try:
            self.progress_bar.config(maximum=len(self.selected_files))
            self.progress_bar.config(value=0)
            
            successful_files = []
            failed_files = []
            
            self.log_message("🚀 Starting batch transcription...", 'info')
            
            for i, file_path in enumerate(self.selected_files):
                try:
                    filename = Path(file_path).name
                    basename = Path(file_path).stem
                    
                    self.progress_var.set(f"Processing {i+1}/{len(self.selected_files)}: {filename}")
                    self.log_message(f"📝 Transcribing: {filename}", 'info')
                    
                    # Transcribe file
                    results = self.transcriber.transcribe_file(
                        file_path, 
                        lambda msg: self.progress_var.set(msg)
                    )
                    
                    # Save all three formats
                    output_dir = Path(self.output_dir)
                    output_dir.mkdir(exist_ok=True)
                    
                    # Save TXT
                    txt_path = output_dir / f"{basename}.txt"
                    with open(txt_path, 'w', encoding='utf-8') as f:
                        f.write(results['txt'])
                    
                    # Save SRT
                    srt_path = output_dir / f"{basename}.srt"
                    with open(srt_path, 'w', encoding='utf-8') as f:
                        f.write(results['srt'])
                    
                    # Save VTT
                    vtt_path = output_dir / f"{basename}.vtt"
                    with open(vtt_path, 'w', encoding='utf-8') as f:
                        f.write(results['vtt'])
                    
                    successful_files.append(filename)
                    self.successful_count += 1
                    self.log_message(f"✅ Success: {filename}", 'success')
                    
                except Exception as e:
                    failed_files.append((Path(file_path).name, str(e)))
                    self.failed_count += 1
                    self.log_message(f"❌ Failed: {Path(file_path).name} - {str(e)}", 'error')
                
                # Update progress and stats
                self.progress_bar.config(value=i + 1)
                self.update_stats()
                self.root.update_idletasks()
            
            # Calculate duration
            duration = time.time() - self.start_time
            
            # Final status
            self.progress_var.set(f"✨ Complete! {len(successful_files)} successful, {len(failed_files)} failed • {duration:.1f}s")
            
            # Save to history
            self.config_manager.add_history_entry(
                len(self.selected_files),
                duration,
                self.successful_count,
                self.failed_count
            )
            
            if successful_files:
                self.download_button.config(state=tk.NORMAL)
                self.log_message(f"🎉 Transcription complete! {len(successful_files)} files processed in {duration:.1f}s", 'success')
                
                # Auto-open output folder if enabled
                if self.config_manager.config.get('auto_open_output'):
                    import subprocess
                    import platform
                    if platform.system() == 'Darwin':  # macOS
                        subprocess.run(['open', self.output_dir])
                    elif platform.system() == 'Windows':
                        subprocess.run(['explorer', self.output_dir])
                    else:  # Linux
                        subprocess.run(['xdg-open', self.output_dir])
            
            if failed_files:
                self.log_message(f"⚠️ {len(failed_files)} files failed. Check log for details.", 'warning')
            
        except Exception as e:
            self.log_message(f"❌ Transcription error: {str(e)}", 'error')
            messagebox.showerror("Transcription Error", str(e))
        
        finally:
            self.is_processing = False
            self.transcribe_button.config(state=tk.NORMAL)
    
    def download_all(self):
        """Create and download a ZIP file with all output files."""
        if not self.output_dir or not os.path.exists(self.output_dir):
            messagebox.showwarning("No Output", "No output files found")
            return
        
        try:
            output_dir = Path(self.output_dir)
            output_files = list(output_dir.glob("*"))
            
            # Filter only transcription files
            transcription_files = [f for f in output_files 
                                  if f.is_file() and f.suffix in ['.txt', '.srt', '.vtt']]
            
            if not transcription_files:
                messagebox.showwarning("No Files", "No transcription files found")
                return
            
            # Create ZIP file
            zip_filename = f"strawberry_transcriptions_{datetime.now().strftime('%Y%m%d_%H%M%S')}.zip"
            zip_path = output_dir / zip_filename
            
            with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
                for file_path in transcription_files:
                    zipf.write(file_path, file_path.name)
            
            self.log_message(f"📦 Created ZIP: {zip_filename} ({len(transcription_files)} files)", 'success')
            
            # Show success message with option to open folder
            result = messagebox.askquestion(
                "ZIP Created Successfully", 
                f"📦 ZIP file created: {zip_filename}\n\n"
                f"Contains {len(transcription_files)} files\n"
                f"Location: {output_dir}\n\n"
                "Would you like to open the output folder?",
                icon='info'
            )
            
            if result == 'yes':
                import subprocess
                import platform
                if platform.system() == 'Darwin':  # macOS
                    subprocess.run(['open', str(output_dir)])
                elif platform.system() == 'Windows':
                    subprocess.run(['explorer', str(output_dir)])
                else:  # Linux
                    subprocess.run(['xdg-open', str(output_dir)])
            
        except Exception as e:
            self.log_message(f"❌ Error creating ZIP: {str(e)}", 'error')
            messagebox.showerror("ZIP Error", f"Failed to create ZIP file:\n{str(e)}")


def main():
    """Main entry point."""
    # Check for required environment variables
    if not os.getenv('OPENAI_API_KEY'):
        messagebox.showerror("Configuration Error", 
                           "OPENAI_API_KEY not found in environment variables.\n"
                           "Please create a .env file with your OpenAI API key.")
        sys.exit(1)
    
    # Create and run the application
    root = tk.Tk()
    app = BatchTranscriberApp(root)
    
    try:
        root.mainloop()
    except KeyboardInterrupt:
        print("\nApplication interrupted by user")
    except Exception as e:
        print(f"Application error: {e}")
        messagebox.showerror("Application Error", str(e))


if __name__ == "__main__":
    main()
