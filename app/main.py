from __future__ import annotations

import logging
import sys

from PySide6.QtWidgets import QApplication

from app.core.dependency_check import check_dependencies, format_missing_dependencies
from app.core.paths import ensure_app_dirs
from app.ui.main_window import MainWindow

logger = logging.getLogger(__name__)


def configure_logging() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    )


def main() -> int:
    configure_logging()
    ensure_app_dirs()

    app = QApplication(sys.argv)
    app.setApplicationName("Reproductor de Video IA")

    status = check_dependencies()
    missing_text = format_missing_dependencies(status)
    if missing_text:
        logger.warning("Dependencias faltantes detectadas:\n%s", missing_text)

    window = MainWindow(missing_dependencies=missing_text)
    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
