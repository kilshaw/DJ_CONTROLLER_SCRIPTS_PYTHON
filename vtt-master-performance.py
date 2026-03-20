import mido
import time

CENTER = 64

def main():
    relative_position = 0

    print("Available MIDI input ports:")
    for i, name in enumerate(mido.get_input_names()):
        print(f"{i}: {name}")
    inport_name = mido.get_input_names()[int(input("Select input: "))]

    print("Available MIDI output ports:")
    for i, name in enumerate(mido.get_output_names()):
        print(f"{i}: {name}")
    outport_name = mido.get_output_names()[int(input("Select output: "))]

    inport = mido.open_input(inport_name)
    outport = mido.open_output(outport_name)

    print("Running (Ctrl+C to exit)...")

    try:
        while True:
            for msg in inport.iter_pending():
                # print(msg)  # optional

                if msg.type == "control_change" and msg.control == 102 and msg.channel == 7:
                    delta = msg.value - CENTER
                    relative_position += delta
                    relative_position = max(0, min(127, relative_position))

                    outport.send(mido.Message("control_change",
                                              channel=0, control=1,
                                              value=relative_position))

                elif msg.type == "control_change" and msg.control == 99 and msg.channel == 7:
                    outport.send(mido.Message("control_change",
                                              channel=0, control=2,
                                              value=msg.value))

            time.sleep(0.001)

    except KeyboardInterrupt:
        print("Stopped.")

if __name__ == "__main__":
    main()
