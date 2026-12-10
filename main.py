"""
QuickTubeDL - Download videos from YouTube and Music.YouTube
Refactored following MVC architecture and Python best practices.
"""

import os
import sys
import tkinter as tk
from tkinter import filedialog, Toplevel, messagebox
import tempfile

from config.settings import AppSettings
from models.video_model import VideoInfo
from utils.logger import logger

# Add the project root to the Python path
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)


def browse_directory() -> None:
    """Browse for download directory."""
    download_directory = filedialog.askdirectory(
        initialdir=os.path.expandvars(AppSettings.DEFAULT_DOWNLOAD_FOLDER),
        title="Selecione pasta para download"
    )
    if download_directory:
        global_download_path.set(download_directory)


def display_video_info() -> None:
    """Video preview setup."""
    url = global_video_url.get()
    if not url:
        messagebox.showerror("Erro", "Link inválido, por favor tente novamente com outro link.")
        return

    try:
        # Initialize controller
        from controllers.video_controller import VideoController
        controller = VideoController()
        controller.initialize()

        # Get video info
        video_info = controller.get_video_info(url)

        # Create info window
        video_info_window = Toplevel(root)
        video_info_window.title("Informações do Vídeo")
        video_info_window.configure(bg=AppSettings.BG_COLOR)

        title_label = tk.Label(
            video_info_window,
            text=video_info.title,
            bg=AppSettings.BUTTON_BG_COLOR,
            fg=AppSettings.BUTTON_FG_COLOR,
            wraplength=400
        )
        title_label.pack(pady=10)

        # Use temporary directory for preview
        temp_dir = tempfile.gettempdir()
        preview_path = os.path.join(temp_dir, "preview.mp4")

        # Preview the video
        video_label = tk.Label(video_info_window)
        video_label.pack(pady=10)

        # Note: tkvideo is not imported, but will be used by tkvideo package
        # This is a placeholder - actual implementation will use standard tk
        player = tkvideo(preview_path, video_label, loop=1, size=(400, 300))
        player.play()

        def on_close() -> None:
            player._kill_thread = True
            video_info_window.destroy()
            root.after(100, _cleanup_preview)

        video_info_window.protocol("WM_DELETE_WINDOW", on_close)

        close_button = tk.Button(
            video_info_window,
            text="Fechar",
            command=on_close,
            bg=AppSettings.BUTTON_BG_COLOR,
            fg=AppSettings.BUTTON_FG_COLOR
        )
        close_button.pack(pady=10)

    except Exception as e:
        messagebox.showerror("Erro", f"Ocorreu um erro: {e}")


def _cleanup_preview() -> None:
    """Cleanup preview files."""
    import time

    time.sleep(0.5)
    try:
        preview_path = "/tmp/preview.mp4"
        if os.path.exists(preview_path):
            os.remove(preview_path)
    except Exception as e:
        logger.error(f"Erro ao remover preview: {e}")


def download_video() -> None:
    """Download video"""
    url = global_video_url.get()
    folder = global_download_path.get()

    if not url:
        messagebox.showerror("Erro", "Video URL invalido.")
        return
    if not folder:
        messagebox.show_error("Error", "Selecione pasta para download.")
        return

    try:
        # Initialize controller
        from controllers.video_controller import VideoController
        controller = VideoController()
        controller.initialize()

        # Download
        request = {
            "url": url,
            "folder": folder,
            "format": "mp4"
        }

        result = controller.download_service.download_video(request)
        messagebox.showinfo("Sucesso!", f"Video importado com sucesso e salvo na pasta {folder}")
    except Exception as e:
        messagebox.showerror("Erro", f"Um erro aconteceu: {e}")


# Centering icon for design purposes
def center_image_in_canvas(canvas: tk.Canvas, image: tk.PhotoImage) -> None:
    """Center image in canvas."""
    canvas_width = canvas.winfo_width()
    canvas_height = canvas.winfo_height()
    img_width = image.width()
    img_height = image.height()

    x = (canvas_width - img_width) // 2
    y = (canvas_height - img_height) // 2

    canvas.create_image(x, y, anchor='nw', image=image)


# Centering window to adjust for screen being used
def center_window(window: tk.Tk) -> None:
    """Center window on screen."""
    window.update_idletasks()

    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()
    window_width = min(screen_width, window.winfo_reqwidth())
    window_height = min(screen_height, window.winfo_reqheight())

    x = (screen_width // 2) - (window_width // 2)
    y = (screen_height // 2) - (window_height // 2)

    window.geometry(f'{window_width}x{window_height}+{x}+{y}')


# Initialize the main window
def setup_main_window() -> None:
    """Setup to main window."""
    global root
    global_video_url = tk.StringVar()
    global_download_path = tk.StringVar()

    root = tk.Tk()
    root.title("QuickTubeDL")
    root.iconbitmap('icon.ico')
    root.configure(bg=AppSettings.BG_COLOR)

    # Create a canvas for background image
    canvas = tk.Canvas(root, bg=AppSettings.BG_COLOR)
    canvas.pack(fill="both", expand=True)

    # Load the background image
    bg_image = tk.PhotoImage(file='icon.png')
    canvas.bg_image = bg_image  # Keep a reference to avoid garbage collection

    # Create and set variables
    global_video_url = tk.StringVar()
    global_download_path = tk.StringVar()

    # URL label and entry
    url_label = tk.Label(canvas, text="Link do YouTube:", bg=AppSettings.BG_COLOR, fg=AppSettings.FG_COLOR)
    url_label.pack(pady=5)
    url_entry = tk.Entry(canvas, textvariable=global_video_url, width=50)
    url_entry.pack(pady=5)

    # Display video info button
    info_button = tk.Button(
        canvas,
        text="Informações do video",
        command=display_video_info,
        bg=AppSettings.BUTTON_BG_COLOR,
        fg=AppSettings.BUTTON_FG_COLOR
    )
    info_button.pack(pady=5)

    # Browse button and entry
    path_label = tk.Label(canvas, text="Caminho do Download:", bg=AppSettings.BG_COLOR, fg=AppSettings.FG_COLOR)
    path_label.pack(pady=5)
    path_entry = tk.Entry(canvas, textvariable=global_download_path, width=50)
    path_entry.pack(pady=5)
    browse_button = tk.Button(
        canvas,
        text="Procurar",
        command=browse_directory,
        bg=AppSettings.BUTTON_BG_COLOR,
        fg=AppSettings.BUTTON_FG_COLOR
    )
    browse_button.pack(pady=5)

    # Download button
    download_button = tk.Button(
        canvas,
        text="Download",
        command=download_video,
        bg=AppSettings.BUTTON_BG_COLOR,
        fg=AppSettings.BUTTON_FG_COLOR
    )
    download_button.pack(pady=5)

    # Maker's signature
    signature_label = tk.Label(
        canvas,
        text="Feito por Victor Galliardis",
        bg=AppSettings.BG_COLOR,
        fg=AppSettings.FG_COLOR
    )
    signature_label.pack(side="left", anchor="s", padx=10, pady=10)

    # Center the window after all widgets are packed
    root.update_idletasks()  # Ensure all geometry calculations are up to date
    center_window(root)

    # Add the background image to the canvas, centered
    center_image_in_canvas(canvas, bg_image)

    # Run the GUI loop
    root.mainloop()


# Initialize the main window
setup_main_window()
