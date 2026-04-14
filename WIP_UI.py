
import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from enum import Enum, auto


class TestStep(Enum):
    INIT = auto()
    CONFIG = auto()
    SETTINGS = auto()
    TEST_1 = auto()

class TestState(Enum):
    RUN = auto()
    STOP = auto()
    PASS = auto()
    FAIL = auto()
    ERROR = auto()


"""Create Main UI."""
MainWindow = ttk.Window(themename="darkly")
MainWindow.title("WIP Production Floor Tracking")
MainWindow.geometry("900x700")

frame1_label = ttk.Label(text="CONNECTION:", font=("Biondi Sans", 14, "bold"))
frame1 = ttk.Labelframe(MainWindow, bootstyle="info", labelwidget=frame1_label)

frame1.pack(pady=20, padx=20, expand=True, fill="x", anchor="nw")


label = ttk.Label(frame1, text="INSTR ADDR:")
label.pack(pady=5, padx=5, anchor="w", side="left")
conn_addr = ttk.Combobox(frame1, bootstyle="info")
conn_addr.pack(padx=5, pady=5, side="left")
button = ttk.Button(frame1, text="Submit", bootstyle="info-outline")
button.pack(padx=10, pady=5, side="left", fill="x")

MainWindow.mainloop()