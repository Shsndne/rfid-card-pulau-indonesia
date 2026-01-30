import serial
import webbrowser
import pyautogui  # Untuk menutup tab browser

# Sesuaikan port dengan yang terdeteksi di Arduino IDE
SERIAL_PORT = "COM8"
BAUD_RATE = 115200

try:
    ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)
    print("Menunggu data dari ESP32...")

    while True:
        data = ser.readline().decode("utf-8").strip()

        if data.startswith("http"):
            print(f"Membuka: {data}")
            webbrowser.open(data)

        elif data.startswith("CLOSE_LAST_OPEN_"):
            quizizz_link = data.replace("CLOSE_LAST_OPEN_", "")
            print("Menutup tab sebelumnya...")
            pyautogui.hotkey("ctrl", "w")  # Menutup tab terakhir
            print(f"Membuka Quizizz: {quizizz_link}")
            webbrowser.open(quizizz_link)

        elif data:
            print(f"Pesan dari ESP32: {data}")

except serial.SerialException:
    print("Gagal menghubungkan ke ESP32. Pastikan port benar dan Arduino IDE tertutup.")
except KeyboardInterrupt:
    print("\nDihentikan oleh pengguna.")