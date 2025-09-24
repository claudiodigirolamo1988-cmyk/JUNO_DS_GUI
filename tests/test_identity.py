import mido
import time

#MIDI port names (from aconnect -l)
out_port_name = 'JUNO-DS MIDI 1'
in_port_name  = 'JUNO-DS MIDI 1'

#Open ports
outport = mido.open_output(out_port_name)
inport  = mido.open_input(in_port_name)

#Identity req
identity_request = mido.Message('sysex', data=[0x7E, 0x7F, 0x06, 0x01])
outport.send(identity_request)
print("Identity request sent, waiting for response...")

#Standby for incoming bytes..
time.sleep(1.5)

# Read pending sysEx msg
for msg in inport.iter_pending():
    if msg.type == 'sysex':
        print("Received sysEx message:", [hex(b) for b in msg.data])

