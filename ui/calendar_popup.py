from PyQt6.QtWidgets import QDialog, QVBoxLayout, QCalendarWidget
from PyQt6.QtCore import QDate, pyqtSignal


class CalendarPopup(QDialog):
    date_selected = pyqtSignal(str)

    def __init__(self, current_date_str, parent=None):
        super().__init__(parent)
        self.setWindowTitle("选择日期")
        self.setFixedSize(320, 280)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)

        self._calendar = QCalendarWidget()
        self._calendar.setGridVisible(True)

        qdate = QDate.fromString(current_date_str, "yyyy-MM-dd")
        self._calendar.setSelectedDate(qdate)

        self._calendar.clicked.connect(self._on_date_clicked)
        layout.addWidget(self._calendar)

    def _on_date_clicked(self, qdate):
        self.date_selected.emit(qdate.toString("yyyy-MM-dd"))
        self.accept()
