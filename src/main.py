import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel

class MainWindow(QMainWindow):
	def __init__(self):
		super().__init__()
		self.setWindowTitle("JUNO DS-88 GUI")
		self.setGeometry(100, 100, 800, 600)
		label = QLabel("Hello JUNO DS GUI!", self)
		label.move(50, 50)

if __name__ == "__main__":
	app = QApplication(sys.argv)
	window = MainWindow()
	window.show()
	sys.exit(app.exec_())
