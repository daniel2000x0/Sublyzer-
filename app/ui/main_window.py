from __future__ import annotations

from pathlib import Path

from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QAction, QKeySequence
from PySide6.QtWidgets import (
    QFileDialog,
    QFrame,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QSlider,
    QStyle,
    QVBoxLayout,
    QWidget,
)

from app.core.paths import SUPPORTED_VIDEO_EXTENSIONS
from app.player.mpv_backend import MpvBackend


class VideoSurface(QFrame):
    def __init__(self) -> None:
        super().__init__()
        self.setFrameShape(QFrame.Shape.StyledPanel)
        self.setMinimumSize(960, 540)
        self.setStyleSheet("background-color: #111111; border: 1px solid #333333;")


class MainWindow(QMainWindow):
    def __init__(self, missing_dependencies: str = "") -> None:
        super().__init__()
        self.setWindowTitle("Reproductor de Video IA (Linux)")
        self.resize(1280, 800)

        self._backend: MpvBackend | None = None
        self._duration = 0.0
        self._seeking = False
        self._missing_dependencies = missing_dependencies

        self._build_ui()
        self._build_menu()
        self._wire_timers()
        self._init_backend()

        if missing_dependencies:
            QMessageBox.warning(self, "Dependencias faltantes", missing_dependencies)

    def _build_ui(self) -> None:
        central = QWidget(self)
        self.setCentralWidget(central)
        root = QVBoxLayout(central)

        self.video_surface = VideoSurface()
        root.addWidget(self.video_surface, stretch=1)

        self.position_slider = QSlider(Qt.Orientation.Horizontal)
        self.position_slider.setRange(0, 1000)
        self.position_slider.sliderPressed.connect(self._on_seek_pressed)
        self.position_slider.sliderReleased.connect(self._on_seek_released)
        self.position_slider.sliderMoved.connect(self._on_seek_moved)
        root.addWidget(self.position_slider)

        controls = QHBoxLayout()
        root.addLayout(controls)

        self.open_button = QPushButton("Abrir")
        self.open_button.clicked.connect(self.open_video_dialog)
        controls.addWidget(self.open_button)

        self.play_button = QPushButton()
        self.play_button.setIcon(self.style().standardIcon(QStyle.StandardPixmap.SP_MediaPlay))
        self.play_button.clicked.connect(self.toggle_play_pause)
        controls.addWidget(self.play_button)

        self.stop_button = QPushButton()
        self.stop_button.setIcon(self.style().standardIcon(QStyle.StandardPixmap.SP_MediaStop))
        self.stop_button.clicked.connect(self.stop)
        controls.addWidget(self.stop_button)

        controls.addSpacing(12)
        controls.addWidget(QLabel("Volumen"))
        self.volume_slider = QSlider(Qt.Orientation.Horizontal)
        self.volume_slider.setRange(0, 150)
        self.volume_slider.setValue(100)
        self.volume_slider.setFixedWidth(160)
        self.volume_slider.valueChanged.connect(self._on_volume_changed)
        controls.addWidget(self.volume_slider)

        controls.addStretch(1)

        self.time_label = QLabel("00:00 / 00:00")
        controls.addWidget(self.time_label)

        self.status_label = QLabel("Listo. Fase 1: reproducción base con mpv.")
        self.status_label.setWordWrap(True)
        root.addWidget(self.status_label)

    def _build_menu(self) -> None:
        file_menu = self.menuBar().addMenu("Archivo")
        open_action = QAction("Abrir video...", self)
        open_action.setShortcut(QKeySequence.StandardKey.Open)
        open_action.triggered.connect(self.open_video_dialog)
        file_menu.addAction(open_action)

        quit_action = QAction("Salir", self)
        quit_action.setShortcut(QKeySequence.StandardKey.Quit)
        quit_action.triggered.connect(self.close)
        file_menu.addAction(quit_action)

        playback_menu = self.menuBar().addMenu("Reproducción")
        play_action = QAction("Reproducir/Pausar", self)
        play_action.setShortcut(QKeySequence(Qt.Key.Key_Space))
        play_action.triggered.connect(self.toggle_play_pause)
        playback_menu.addAction(play_action)

    def _wire_timers(self) -> None:
        self.ui_timer = QTimer(self)
        self.ui_timer.setInterval(250)
        self.ui_timer.timeout.connect(self._sync_ui_from_backend)
        self.ui_timer.start()

    def _init_backend(self) -> None:
        try:
            wid = int(self.video_surface.winId())
            self._backend = MpvBackend(wid=wid)
            self._backend.observe_property("duration", self._on_duration)
            self._backend.observe_property("pause", self._on_pause_changed)
        except Exception as exc:
            self._backend = None
            self.status_label.setText(f"Error inicializando mpv: {exc}")
            self.play_button.setEnabled(False)
            self.stop_button.setEnabled(False)

    def _on_duration(self, value: object) -> None:
        try:
            self._duration = float(value) if value else 0.0
        except Exception:
            self._duration = 0.0

    def _on_pause_changed(self, value: object) -> None:
        paused = bool(value) if value is not None else True
        icon = QStyle.StandardPixmap.SP_MediaPlay if paused else QStyle.StandardPixmap.SP_MediaPause
        self.play_button.setIcon(self.style().standardIcon(icon))

    def open_video_dialog(self) -> None:
        filters = "Videos (*.mp4 *.mkv *.avi *.mov *.webm *.m4v);;Todos los archivos (*)"
        path, _ = QFileDialog.getOpenFileName(self, "Abrir video", str(Path.home()), filters)
        if path:
            self.load_video(path)

    def load_video(self, path: str) -> None:
        if not self._backend:
            QMessageBox.critical(self, "Reproducción no disponible", "mpv/libmpv no está inicializado.")
            return
        ext = Path(path).suffix.lower()
        if ext and ext not in SUPPORTED_VIDEO_EXTENSIONS:
            # Permitimos intentar abrir igual, pero avisamos.
            self.status_label.setText(f"Formato no listado ({ext}), intentando reproducir con mpv...")
        try:
            self._backend.load(path)
            self._backend.play()
            self.status_label.setText(f"Reproduciendo: {Path(path).name}")
        except Exception as exc:
            QMessageBox.critical(self, "Error al abrir video", str(exc))
            self.status_label.setText("Error al cargar el video.")

    def toggle_play_pause(self) -> None:
        if not self._backend:
            return
        try:
            self._backend.toggle_pause()
        except Exception as exc:
            self.status_label.setText(f"Error de reproducción: {exc}")

    def stop(self) -> None:
        if not self._backend:
            return
        self._backend.stop()
        self.status_label.setText("Reproducción detenida.")

    def _on_volume_changed(self, value: int) -> None:
        if self._backend:
            self._backend.set_volume(value)

    def _on_seek_pressed(self) -> None:
        self._seeking = True

    def _on_seek_released(self) -> None:
        self._seeking = False
        self._apply_seek_slider()

    def _on_seek_moved(self, _value: int) -> None:
        if self._duration > 0:
            pos = (self.position_slider.value() / 1000.0) * self._duration
            self.time_label.setText(f"{self._fmt_time(pos)} / {self._fmt_time(self._duration)}")

    def _apply_seek_slider(self) -> None:
        if not self._backend or self._duration <= 0:
            return
        pos = (self.position_slider.value() / 1000.0) * self._duration
        self._backend.seek(pos)

    def _sync_ui_from_backend(self) -> None:
        if not self._backend:
            return
        try:
            pos = float(getattr(self._backend.mpv, "time_pos", 0.0) or 0.0)
        except Exception:
            pos = 0.0
        if self._duration > 0:
            if not self._seeking:
                self.position_slider.blockSignals(True)
                self.position_slider.setValue(int((pos / self._duration) * 1000))
                self.position_slider.blockSignals(False)
            self.time_label.setText(f"{self._fmt_time(pos)} / {self._fmt_time(self._duration)}")
        else:
            self.time_label.setText(f"{self._fmt_time(pos)} / 00:00")

    @staticmethod
    def _fmt_time(seconds: float) -> str:
        seconds = max(0, int(seconds))
        h = seconds // 3600
        m = (seconds % 3600) // 60
        s = seconds % 60
        if h:
            return f"{h:02d}:{m:02d}:{s:02d}"
        return f"{m:02d}:{s:02d}"

    def closeEvent(self, event) -> None:  # noqa: N802 (Qt API)
        if self._backend:
            self._backend.shutdown()
        super().closeEvent(event)
