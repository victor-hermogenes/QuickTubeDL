"""
GUI view layer following MVC architecture.
Based on: https://www.kaashivinfotech.com/blog/mvc-architecture-aspnet-java/
"""

import tkinter as tk
from tkinter import filedialog, messagebox, Toplevel, Canvas, Frame
import threading
import os
import tempfile

from models.video_model import VideoInfo, VideoPreview
from controllers.video_controller import VideoController
from utils.logger import logger
from config.settings import AppSettings


class VideoView:
    """
    Main application GUI view.
    """

    def __init__(self, controller: VideoController):
        self.controller = controller
        self.root = tk.Tk()
        self.video_url = tk.StringVar()
        self.download_path = tk.StringVar()

        self._setup_window()
        self._setup_background()
        self._setup_widgets()
        self._setup_buttons()

    def _setup_window(self) -> None:
        """Setup main window."""
        self.root.title("QuickTubeDL")
        self.root.iconbitmap("icon.ico")
        self.root.configure(bg=AppSettings.BG_COLOR)

    def _setup_background(self) -> None:
        """Setup background image."""
        canvas = Canvas(self.root, bg=AppSettings.BG_COLOR)
        canvas.pack(fill="both", expand=True)

        # Load background image
        bg_image = tk.PhotoImage(file="icon.png")
        canvas.bg_image = bg_image

        # Center the image
        self._center_image_in_canvas(canvas, bg_image)

    def _center_image_in_canvas(self, canvas: tk.Canvas, image: tk.PhotoImage) -> None:
        """Center image in canvas."""
        canvas_width = canvas.winfo_width()
        canvas_height = canvas.winfo_height()
        img_width = image.width()
        img_height = image.height()

        x = (canvas_width - img_width) // 2
        y = (canvas_height - img_height) // 2

        canvas.create_image(x, y, anchor="nw", image=image)

    def _setup_widgets(self) -> None:
        """Setup UI widgets."""
        # URL entry
        url_label = tk.Label(self.root, text="Link do YouTube:", bg=AppSettings.BG_COLOR, fg=AppSettings.FG_COLOR)
        url_label.pack(pady=5)
        self.video_url_entry = tk.Entry(self.root, textvariable=self.video_url, width=50)
        self.video_url_entry.pack(pady=5)

        # Display video info button
        self.info_button = tk.Button(
            self.root,
            text="Informações do video",
            command=self._display_video_info,
            bg=AppSettings.BUTTON_BG_COLOR,
            fg=AppSettings.BUTTON_FG_COLOR
        )
        self.info_button.pack(pady=5)

        # Download path entry
        path_label = tk.Label(self.root, text="Caminho do Download:", bg=AppSettings.BG_COLOR, fg=AppSettings.FG_COLOR)
        path_label.pack(pady=5)
        self.path_entry = tk.Entry(self.root, textvariable=self.download_path, width=50)
        self.path_entry.pack(pady=5)

        # Browse button
        self.browse_button = tk.Button(
            self.root,
            text="Procurar",
            command=self._browse_directory,
            bg=AppSettings.BUTTON_BG_COLOR,
            fg=AppSettings.BUTTON_FG_COLOR
        )
        self.browse_button.pack(pady=5)

        # Download button
        self.download_button = tk.Button(
            self.root,
            text="Download",
            command=self._download_video,
            bg=AppSettings.BUTTON_BG_COLOR,
            fg=AppSettings.BUTTON_FG_COLOR
        )
        self.download_button.pack(pady=5)

        # Signature label
        signature_label = tk.Label(self.root, text="Feito por Victor Galliardis", bg=AppSettings.BG_COLOR, fg=AppSettings.FG_COLOR)
        signature_label.pack(side="left", anchor="s", padx=10, pady=10)

    def _browse_directory(self) -> None:
        """Browse for download directory."""
        download_directory = filedialog.askdirectory(
            initialdir=os.path.expandvars(AppSettings.DEFAULT_DOWNLOAD_FOLDER),
            title="Selecione pasta para download"
        )
        if download_directory:
            self.download_path.set(download_directory)

    def _display_video_info(self) -> None:
        """Display video information."""
        url = self.video_url.get()
        if not url:
            messagebox.showerror("Erro", "Link inválido, por favor tente novamente com outro link.")
            return

        try:
            video_info = self.controller.get_video_info(url)
            self._show_info_window(video_info)
        except Exception as e:
            messagebox.showerror("Erro", f"Ocorreu um erro: {e}")

    def _show_info_window(self, video_info: VideoInfo) -> None:
        """Show video info window."""
        video_info_window = Toplevel(self.root)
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
        player = tkvideo(preview_path, video_label, loop=1, size=(400, 300))
        player.play()

        def on_close() -> None:
            player._kill_thread = True
            video_info_window.destroy()
            self.root.after(100, self._cleanup_preview)

        video_info_window.protocol("WM_DELETE_WINDOW", on_close)

        close_button = tk.Button(
            video_info_window,
            text="Fechar",
            command=on_close,
            bg=AppSettings.BUTTON_BG_COLOR,
            fg=AppSettings.BUTTON_FG_COLOR
        )
        close_button.pack(pady=10)

    def _cleanup_preview(self) -> None:
        """Cleanup preview files."""
        import time

        time.sleep(0.5)
        try:
            preview_path = "/tmp/preview.mp4"
            if os.path.exists(preview_path):
                os.remove(preview_path)
        except Exception as e:
            logger.error(f"Erro ao remover preview: {e}")

    def _download_video(self) -> None:
        """Download video."""
        url = self.video_url.get()
        folder = self.download_path.get()

        if not url:
            messagebox.showerror("Erro", "Video URL invalido.")
            return
        if not folder:
            messagebox.show_error("Error", "Selecione pasta para download.")
            return

        request = {
            "url": url,
            "folder": folder,
            "format": "mp4"
        }

        try:
            result = self.download_service.download_video(request)
            messagebox.showinfo("Sucesso!", f"Video importado com sucesso e salvo na pasta {folder}")
        except Exception as e:
            messagebox.showerror("Erro", f"Um erro aconteceu: {e}")

    def main_loop(self) -> None:
        """Run the main GUI loop."""
        self.root.mainloop()

    def center_window(self) -> None:
        """Center the window on screen."""
        self.root.update_idletasks()
        self._center_window(self.root)

    def _center_window(self, window: tk.Tk) -> None:
        """Center window on screen."""
        screen_width = window.winfo_screenwidth()
        screen_height = window.winfo_screenheight()
        window_width = min(screen_width, window.winfo_reqwidth())
        window_height = min(screen_height, window.winfo_reqheight())

        x = (screen_width // 2) - (window_width // 2)
        y = (screen_height // 2) - (window_height // 2)
        window.geometry(f"{window_width}x{window_height}+{x}+{y}")


# Initialize the application
if __name__ == "__main__":
    controller = VideoController()
    controller.initialize()
    
    app = VideoView(controller)
    app.center_window()
    app.main_loop()
