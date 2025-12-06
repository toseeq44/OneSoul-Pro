"""Entry point for OneSoul Pro desktop application."""

import sys
from PySide6.QtWidgets import QApplication
from onesoul.ui.main_window import MainWindow
from onesoul.core.theme_manager import apply_theme


def main() -> None:
    app = QApplication(sys.argv)

    # Apply dark theme
    apply_theme(app, "dark")

    # Create and show main window
    window = MainWindow()
    window.set_app_instance(app)
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
