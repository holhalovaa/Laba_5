import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QVBoxLayout

class SimpleWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()
    
    def initUI(self):
        self.label = QLabel("Привет, PyQt5!", self)
        self.button = QPushButton("Нажми меня", self)
        
        self.button.clicked.connect(self.on_button_click)
        
        layout = QVBoxLayout()
        layout.addWidget(self.label)
        layout.addWidget(self.button)
        
        self.setLayout(layout)
        
        self.setWindowTitle("Простое окно PyQt5")
        self.setGeometry(300, 300, 300, 150)
    
    def on_button_click(self):
        self.label.setText("Кнопка была нажата!")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = SimpleWindow()
    window.show()
    sys.exit(app.exec_())