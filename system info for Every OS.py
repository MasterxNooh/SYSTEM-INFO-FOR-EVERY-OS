import sys
import platform
import psutil
import socket
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QTextEdit, QTabWidget
)
from PyQt5.QtGui import QFont, QColor, QPalette


def get_system_info():
    info = {}

    info["System"] = platform.system()
    info["Release"] = platform.release()
    info["Version"] = platform.version()
    info["Machine"] = platform.machine()
    info["Processor"] = platform.processor()

    # CPU
    info["CPU Cores"] = psutil.cpu_count(logical=False)
    info["Total Threads"] = psutil.cpu_count(logical=True)
    info["CPU Usage"] = f"{psutil.cpu_percent()}%"

    # RAM
    mem = psutil.virtual_memory()
    info["RAM"] = f"{mem.used / (1024**3):.2f} GB used / {mem.total / (1024**3):.2f} GB total ({mem.percent}%)"

    # Disk
    disks = []
    for p in psutil.disk_partitions():
        try:
            usage = psutil.disk_usage(p.mountpoint)
            disks.append(
                f"Drive: {p.device}\n"
                f"  Mount: {p.mountpoint}\n"
                f"  FS: {p.fstype}\n"
                f"  Used: {usage.used / (1024**3):.2f} GB / {usage.total / (1024**3):.2f} GB ({usage.percent}%)\n"
            )
        except:
            continue
    info["Disks"] = "\n".join(disks) if disks else "No disk info available"

    # Network
    hostname = socket.gethostname()
    try:
        ip = socket.gethostbyname(hostname)
    except:
        ip = "Unavailable"
    info["Network"] = f"Hostname: {hostname}\nIP Address: {ip}"

    return info


class NeonSystemApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("System Information ⚡")
        self.setGeometry(200, 100, 800, 500)

        # Neon cyber style
        palette = QPalette()
        palette.setColor(QPalette.Window, QColor("#0f0f0f"))   # Dark background
        palette.setColor(QPalette.WindowText, QColor("#00fff7"))  # Neon cyan text
        self.setPalette(palette)

        font = QFont("Consolas", 11)
        self.setFont(font)

        layout = QVBoxLayout()
        tabs = QTabWidget()
        tabs.setStyleSheet("""
            QTabBar::tab {
                background: #111111;
                color: #00fff7;
                padding: 10px;
                border: 2px solid #00fff7;
                border-radius: 8px;
                margin: 2px;
            }
            QTabBar::tab:selected {
                background: #ff009d;
                color: white;
            }
            QTabWidget::pane {
                border: 2px solid #00fff7;
                background: #0a0a0a;
            }
            QTextEdit {
                background: #111111;
                color: #00ffea;
                border: none;
                font-family: Consolas, monospace;
                font-size: 12pt;
            }
        """)

        info = get_system_info()

        # Tabs
        self.add_tab(tabs, "System", 
            f"Operating System: {info['System']} {info['Release']}\n"
            f"Version: {info['Version']}\n"
            f"Machine: {info['Machine']}\n"
            f"Processor: {info['Processor']}\n"
        )

        self.add_tab(tabs, "CPU", 
            f"Physical Cores: {info['CPU Cores']}\n"
            f"Logical Threads: {info['Total Threads']}\n"
            f"Current Usage: {info['CPU Usage']}\n"
        )

        self.add_tab(tabs, "Memory", info["RAM"])
        self.add_tab(tabs, "Disks", info["Disks"])
        self.add_tab(tabs, "Network", info["Network"])

        layout.addWidget(tabs)
        self.setLayout(layout)

    def add_tab(self, tabs, title, text):
        page = QTextEdit()
        page.setReadOnly(True)
        page.setText(text)
        tabs.addTab(page, title)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = NeonSystemApp()
    window.show()
    sys.exit(app.exec_())
