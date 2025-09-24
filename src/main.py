# required to start the PyQt app (sys.argv)
import sys	

# required to manage MIDI communication (sent/receive messages)
import mido 

# PyQt.QtWidgets contains actually the GUI widget, e.g., the window itself, buttons, layout, etc.
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel, QPushButton, QVBoxLayout, QWidget

# PyQt5.QtCore.QTimer allows functions to be executed periodically, without blocking GUI
from PyQt5.QtCore import QTimer


class MainWindow(QMainWindow):	# MainWindow inherits from QMainWindow (main window of GUI)
	def __init__(self):
		super().__init__()
		self.setWindowTitle("JUNO DS-88 GUI")
		self.setGeometry(100, 100, 800, 600)

		# Layout & widget
		layout = QVBoxLayout()	# Vertical arrangement of widgets (QVBoxLayout)
		self.status_label = QLabel("Status: not connected") # Label to show status (connected | request sent | received SysEx) (QLabel)
		layout.addWidget(self.status_label)

		self.button_id_request = QPushButton("Send ID request")	# The button to send ID req (QPushButton)
		self.button_id_request.clicked.connect(self.send_identity_request)	# To connect the click of button to the function self.send_identity_request
		layout.addWidget(self.button_id_request)

		container = QWidget() # QWidget + setLayout is the layout container, centered with setCentralWidget
		container.setLayout(layout)
		self.setCentralWidget(container)

		# JUNO DS MIDI port definition & initialization
		self.inport = None
		self.outport = None
		self.setup_midi_ports()	# Call to setup_midi_ports function to input/output MIDI

		# Timer that calls read_midi_messages each 100 ms to refresh the GUI (without blocking main thread)
		self.timer = QTimer()
		self.timer.timeout.connect(self.read_midi_messages)
		self.timer.start(100)
	
	# Function trying to open MIDI port of JUNO: if it works it labels "port opened", conversely launches exception
	def setup_midi_ports(self):
		try:
			self.outport = mido.open_output('JUNO-DS MIDI 1')
			self.inport = mido.open_input('JUNO-DS MIDI 1')
			self.status_label.setText("Status: MIDI ports opened")
		except Exception as e:
			self.status_label.setText(f"Error opening MIDI ports: {e}")
	
	# Function to send ID req to the JUNO: it checks if the port is opened, then builds the sysex message to request ID, sends it, refreshes label
	# Recall that Identity Request (Universal Non-Realtime) is formatted as F0 7E <dev> 06 01 F7
	def send_identity_request(self):
		if self.outport:
			identity_request = mido.Message('sysex', data = [0x7E, 0x7F, 0x06, 0x01])
			self.outport.send(identity_request)
			self.status_label.setText("Identity request sent...")
	
	# The method checks that input MIDI port is opened, reads received messages through iter_pending() to avoid GUI blocking and shows them (if SysEx)
	def read_midi_messages(self):
		if self.inport:
			for msg in self.inport.iter_pending():
				if msg.type == 'sysex':
					hex_msg = [hex(b) for b in msg.data]
					self.status_label.setText(f"SysEx received: {hex_msg}")
					print("SysEx received:", hex_msg)

if __name__ == "__main__":
	app = QApplication(sys.argv)
	window = MainWindow()
	window.show()
	sys.exit(app.exec_())
