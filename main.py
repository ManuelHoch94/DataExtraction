"""Entry point — launches the PyQt5 GUI application."""

from __future__ import annotations

import sys

from dotenv import load_dotenv


def main() -> None:
    load_dotenv()

    # Qt must be imported after dotenv so QT_QPA_PLATFORM is set in time for CI
    from PyQt5.QtWidgets import QApplication  # noqa: PLC0415

    app = QApplication(sys.argv)
    app.setApplicationName("DataExtraction")
    app.setApplicationVersion("0.1.0")

    # GUI modules are imported lazily so the app fails fast on missing Qt
    from src.gui.main_window import MainWindow  # noqa: PLC0415

    window = MainWindow()
    window.show()

    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
