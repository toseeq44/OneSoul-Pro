"""Custom input components for OneSoul Pro."""

from PySide6.QtWidgets import (
    QLineEdit, QTextEdit, QPlainTextEdit, QComboBox,
    QSpinBox, QDoubleSpinBox, QSlider, QLabel, QWidget,
    QHBoxLayout, QVBoxLayout
)
from PySide6.QtCore import Qt, Signal


class TextInput(QLineEdit):
    """Single-line text input with dark theme styling."""

    def __init__(self, placeholder: str = "", parent=None) -> None:
        super().__init__(parent)
        if placeholder:
            self.setPlaceholderText(placeholder)


class MultiLineInput(QPlainTextEdit):
    """Multi-line text input with dark theme styling."""

    def __init__(self, placeholder: str = "", parent=None) -> None:
        super().__init__(parent)
        if placeholder:
            self.setPlaceholderText(placeholder)


class Dropdown(QComboBox):
    """Dropdown/Select input with dark theme styling."""

    def __init__(self, items: list[str] = None, parent=None) -> None:
        super().__init__(parent)
        if items:
            self.addItems(items)


class NumberInput(QSpinBox):
    """Integer number input with spinners."""

    def __init__(self, min_val: int = 0, max_val: int = 100, default: int = 0, parent=None) -> None:
        super().__init__(parent)
        self.setMinimum(min_val)
        self.setMaximum(max_val)
        self.setValue(default)


class DecimalInput(QDoubleSpinBox):
    """Decimal number input with spinners."""

    def __init__(self, min_val: float = 0.0, max_val: float = 1.0,
                 default: float = 0.0, decimals: int = 2, parent=None) -> None:
        super().__init__(parent)
        self.setMinimum(min_val)
        self.setMaximum(max_val)
        self.setValue(default)
        self.setDecimals(decimals)


class LabeledSlider(QWidget):
    """Slider with label and value display."""

    valueChanged = Signal(int)

    def __init__(self, label: str, min_val: int = 0, max_val: int = 100,
                 default: int = 50, parent=None) -> None:
        super().__init__(parent)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)

        # Header with label and value
        header_layout = QHBoxLayout()
        self.label = QLabel(label)
        self.value_label = QLabel(str(default))
        self.value_label.setAlignment(Qt.AlignRight)

        header_layout.addWidget(self.label)
        header_layout.addStretch()
        header_layout.addWidget(self.value_label)

        # Slider
        self.slider = QSlider(Qt.Horizontal)
        self.slider.setMinimum(min_val)
        self.slider.setMaximum(max_val)
        self.slider.setValue(default)
        self.slider.valueChanged.connect(self._on_value_changed)

        layout.addLayout(header_layout)
        layout.addWidget(self.slider)

    def _on_value_changed(self, value: int) -> None:
        """Handle slider value change."""
        self.value_label.setText(str(value))
        self.valueChanged.emit(value)

    def value(self) -> int:
        """Get current slider value."""
        return self.slider.value()

    def setValue(self, value: int) -> None:
        """Set slider value."""
        self.slider.setValue(value)


class LabeledDecimalSlider(QWidget):
    """Slider with label and decimal value display."""

    valueChanged = Signal(float)

    def __init__(self, label: str, min_val: float = 0.0, max_val: float = 1.0,
                 default: float = 0.5, step: float = 0.1, parent=None) -> None:
        super().__init__(parent)

        self.min_val = min_val
        self.max_val = max_val
        self.step = step

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)

        # Header with label and value
        header_layout = QHBoxLayout()
        self.label = QLabel(label)
        self.value_label = QLabel(f"{default:.2f}")
        self.value_label.setAlignment(Qt.AlignRight)

        header_layout.addWidget(self.label)
        header_layout.addStretch()
        header_layout.addWidget(self.value_label)

        # Slider (integer, converted to float)
        self.slider = QSlider(Qt.Horizontal)
        steps = int((max_val - min_val) / step)
        self.slider.setMinimum(0)
        self.slider.setMaximum(steps)
        self.slider.setValue(int((default - min_val) / step))
        self.slider.valueChanged.connect(self._on_value_changed)

        layout.addLayout(header_layout)
        layout.addWidget(self.slider)

    def _on_value_changed(self, value: int) -> None:
        """Handle slider value change."""
        float_val = self.min_val + (value * self.step)
        self.value_label.setText(f"{float_val:.2f}")
        self.valueChanged.emit(float_val)

    def value(self) -> float:
        """Get current slider value as float."""
        return self.min_val + (self.slider.value() * self.step)

    def setValue(self, value: float) -> None:
        """Set slider value from float."""
        slider_val = int((value - self.min_val) / self.step)
        self.slider.setValue(slider_val)
