import tkinter as tk
from tkinter import messagebox
import socket
import threading

def scan_ip(ip):
    try:
        socket.setdefaulttimeout(0.3)
        host = socket.gethostbyaddr(ip)

        result_box.insert(
            tk.END,
            f"{ip} - ACTIVE - {host[0]}\n"
        )

    except:
        pass

def start_scan():

    base_ip = ip_entry.get().strip()

    if not base_ip:
        messagebox.showwarning(
            "Warning",
            "Please enter a network prefix."
        )
        return

    result_box.delete("1.0", tk.END)

    for i in range(1, 255):

        ip = f"{base_ip}.{i}"

        thread = threading.Thread(
            target=scan_ip,
            args=(ip,)
        )

        thread.daemon = True
        thread.start()

root = tk.Tk()

root.title("Active IP Scanner")
root.geometry("750x550")

title = tk.Label(
    root,
    text="Active IP Scanner",
    font=("Arial", 20, "bold")
)

title.pack(pady=15)

ip_entry = tk.Entry(
    root,
    width=40,
    font=("Arial", 12)
)

ip_entry.insert(0, "192.168.1")

ip_entry.pack(pady=10)

scan_button = tk.Button(
    root,
    text="Start Scan",
    command=start_scan,
    font=("Arial", 12)
)

scan_button.pack(pady=10)

result_box = tk.Text(
    root,
    width=85,
    height=25,
    font=("Consolas", 10)
)

result_box.pack(pady=10)

root.mainloop()
