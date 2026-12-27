# IntelliGauge CAN Simulator

A lightweight Python utility for simulating CAN-formatted data streams over a serial connection.

Developed as a supporting tool within the **IntelliGauge project**, this simulator generates CAN messages and transmits them through a serial port. It is primarily intended for developing, testing, and debugging the IntelliGauge CAN Analyzer without requiring a continuous connection to a vehicle's OBD-II port.

**Note:** This application simulates CAN-formatted serial data streams. It does not generate physical CAN bus signals or communicate directly with a CAN transceiver.


## Features

- CAN-formatted message generation
- Serial communication over configurable COM ports
- Configurable baud rate and transmission interval
- Dynamic random data generation
- Millisecond timestamps relative to simulator startup
- Lightweight implementation with minimal dependencies
- Compatible with virtual serial port pairs

## Message Format

Each transmitted message follows this format:

```text
[62439 ms] ID: 0x348 STD  DLC: 8 DATA: 00 2F 47 42 A1 35 00 40
```

| Field | Description |
|---|---|
| Timestamp | Elapsed time since simulator startup (ms) |
| ID | CAN message identifier |
| STD | Standard CAN frame (11-bit identifier) |
| DLC | Data Length Code |
| DATA | CAN frame payload (8 bytes) |

Timestamps are generated using Python's high-resolution performance counter and represent elapsed time immediately before serial transmission.

## Requirements

- Python 3.x
- pySerial

Install the required dependency:

```bash
pip install pyserial
```

## Configuration

Edit the following parameters in `main.py`:

```python
PORT = "COM100"
BAUD_RATE = 115200
INTERVAL_MS = 100
```

| Parameter | Description |
|---|---|
| `PORT` | Serial communication port |
| `BAUD_RATE` | Serial transmission speed |
| `INTERVAL_MS` | Message transmission interval in milliseconds |

Make sure the selected serial port and baud rate match the receiving application.
Message format could also be modified

## Virtual Serial Port Setup

For testing the simulator without physical hardware, it is recommended to use **[com0com](https://com0com.sourceforge.net/)**, an open-source virtual null-modem emulator for Windows.

com0com creates virtual COM port pairs that allow two applications to communicate as if they were connected through a physical serial cable.

For monitoring and capturing incoming serial messages, **[CoolTerm](https://freeware.the-meiers.org/)** is recommended. The repository includes a configuration file with the suggested CoolTerm settings. However, any other serial terminal application can be used.

## Developer

**Avram Kovačević**

Creator of IntelliGauge


## License

GNU GENERAL PUBLIC LICENSE