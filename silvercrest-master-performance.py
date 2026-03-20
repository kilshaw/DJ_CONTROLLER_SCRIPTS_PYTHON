import mido
import time

# Platter relative step values
JOG_FORWARD = 127
JOG_BACKWARD = 1

def main():
    jog1_pos = 0  # Platter 1 (CC 24)
    jog2_pos = 0  # Platter 2 (CC 25)

    print("Available MIDI input ports:")
    inputs = mido.get_input_names()
    for i, name in enumerate(inputs):
        print(f"{i}: {name}")
    inport_name = inputs[int(input("Select input: "))]

    print("Available MIDI output ports:")
    outputs = mido.get_output_names()
    for i, name in enumerate(outputs):
        print(f"{i}: {name}")
    outport_name = outputs[int(input("Select output: "))]

    inport = mido.open_input(inport_name)
    outport = mido.open_output(outport_name)

    print("Running (Ctrl+C to exit)...")

    try:
        while True:
            for msg in inport.iter_pending():
                # Platter 1 (CC 24) - reversed
                if msg.type == "control_change" and msg.control == 24 and msg.channel == 0:
                    if msg.value == JOG_FORWARD:
                        delta = -1  # reversed
                    elif msg.value == JOG_BACKWARD:
                        delta = 1   # reversed
                    else:
                        delta = 0

                    jog1_pos += delta
                    jog1_pos = max(0, min(127, jog1_pos))

                    out_msg = mido.Message(
                        "control_change",
                        channel=0,
                        control=1,  # output CC1
                        value=jog1_pos
                    )
                    outport.send(out_msg)

                # Platter 2 (CC 25)
                elif msg.type == "control_change" and msg.control == 25 and msg.channel == 0:
                    if msg.value == JOG_FORWARD:
                        delta = 1
                    elif msg.value == JOG_BACKWARD:
                        delta = -1
                    else:
                        delta = 0

                    jog2_pos += delta
                    jog2_pos = max(0, min(127, jog2_pos))

                    out_msg = mido.Message(
                        "control_change",
                        channel=0,
                        control=3,  # output CC3
                        value=jog2_pos
                    )
                    outport.send(out_msg)

            time.sleep(0.001)

    except KeyboardInterrupt:
        print("Stopped.")

if __name__ == "__main__":
    main()
