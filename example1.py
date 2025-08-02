import sys
from PyQt6.QtWidgets import QApplication, QWidget, QPushButton, QGridLayout, QLineEdit, \
    QComboBox, QLabel

class Speed_calculation(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Average Speed Calculator")
        grid = QGridLayout()

        # Add input labels and input boxes
        distance_label = QLabel("Distance : ")
        self.distance_line_edit = QLineEdit()

        time_label = QLabel("Time : ")
        self.time_line_edit = QLineEdit()

        calculate_button = QPushButton(" Calculate Speed ")
        calculate_button.clicked.connect(self.calculate) # for callback we should not declare it like method

        self.output_label = QLabel("")

        # Add dropdown and its values
        self.combo_attr = QComboBox()
        self.combo_attr.addItems(["Metric (km)" , "Imperial (miles)"])

        grid.addWidget(distance_label, 0, 0)
        grid.addWidget(self.distance_line_edit, 0, 1)
        grid.addWidget(time_label, 1, 0)
        grid.addWidget(self.time_line_edit, 1, 1)
        grid.addWidget(self.combo_attr, 0, 3 , 1, 1)
        grid.addWidget(calculate_button, 2,1,2,2)
        grid.addWidget(self.output_label, 4, 0, 1, 3)

        self.setLayout(grid)

    def calculate(self):
        dist = float(self.distance_line_edit.text())
        time_taken = float(self.time_line_edit.text())

        speed = dist/time_taken

        if self.combo_attr.currentText() == 'Metric (km)':
            speed = round(speed, 2)
            unit = 'km/h'

        if self.combo_attr.currentText() == 'Imperial (miles)':
            speed = round(speed * 0.621371, 2)
            unit = 'mph'

        self.output_label.setText(f"Average speed is {speed} {unit}")


app = QApplication(sys.argv)
calculator = Speed_calculation()
calculator.show()
sys.exit(app.exec())









