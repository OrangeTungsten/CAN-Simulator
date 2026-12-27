#   ___ _   _ _____ _____ _     _     ___ ____      _     _   _  ____ _____
#  |_ _| \ | |_   _| ____| |   | |   |_ _/ ___|    / \   | | | |/ ___| ____|
#   | ||  \| | | | |  _| | |   | |    | | |  _    / _ \  | | | | |  _|  _|
#   | || |\  | | | | |___| |___| |___ | | |_| |  / ___ \ | |_| | |_| | |___
#  |___|_| \_| |_| |_____|_____|_____|___\____| /_/   \_\ \___/ \____|_____|
#
#                   CAN BUS SIMULATOR
# ================================================================
#
#  DEVELOPER : Avram Kovacevic
#  PROJECT   : IntelliGauge
#  PURPOSE   : CAN Bus data simulation for CAN Analyzer development
#  VERSION   : 1.0
#
#  This is a supporting development tool within the IntelliGauge
#  automotive electronics project.
#
#  December 2026
# ================================================================

import random
import time
import serial


PORT = "COM100" #Use com0com or simmilar tool to create a virtual serial port on your machine
BAUD_RATE = 115200
INTERVAL_MS = 100

try:
  ser = serial.Serial(PORT, BAUD_RATE, timeout=1)
  start_time_ns = time.perf_counter_ns()
  print(f"Simulator started on {PORT} (interval: {INTERVAL_MS} ms)...")

  while True:
    # Generatin random numbers
    b1 = f"{random.randint(0, 255):02X}"
    b2 = f"{random.randint(0, 255):02X}"

    # Timestamp
    elapsed_ms = (time.perf_counter_ns() - start_time_ns) // 1_000_000

    # Format
    message = (
      f"[{elapsed_ms} ms] "
      f"ID: 0x348 STD  DLC: 8 DATA: 00 2F 47 42 {b1} {b2} 00 40\r\n"
    )

    ser.write(message.encode("ascii"))
    time.sleep(INTERVAL_MS / 1000.0)

except serial.SerialException as e:
  print(f"Error opening port: {e}")
except KeyboardInterrupt:
  print("\nSimulator halted.")
finally:
  if "ser" in locals() and ser.is_open:
    ser.close()