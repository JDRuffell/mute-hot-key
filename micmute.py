import time
import threading
import tkinter as tk
import keyboard
from ctypes import cast, POINTER
from comtypes import CLSCTX_ALL, CoInitialize
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
from pycaw.constants import EDataFlow

# CONFIGURATION
DEVICE_NAME_IDENTIFIER = "Logitech G430"
UNMUTED_VOLUME_SCALAR = 0.98  # 98% volume when unmuted

# Window size & layout dimensions (increased height to prevent clipping)
WIN_WIDTH = 180
WIN_HEIGHT = 54
MARGIN_RIGHT = 30
MARGIN_BOTTOM = 60

# --- Modern OSD Popup with Fixed Height ---
def show_osd(status_text, volume_pct, is_muted):
    def _run():
        root = tk.Tk()
        root.overrideredirect(True)  # Borderless window
        root.attributes("-topmost", True)
        
        # Modern Dark Theme Colors
        bg_color = "#1e1e1e"
        accent_color = "#ef5350" if is_muted else "#66bb6a"
        text_color = "#ffffff"
        sub_text_color = "#b0b0b0"

        root.configure(bg=bg_color)
        root.attributes("-alpha", 0.0)

        # Dynamic screen positioning (bottom right)
        screen_width = root.winfo_screenwidth()
        screen_height = root.winfo_screenheight()
        pos_x = screen_width - WIN_WIDTH - MARGIN_RIGHT
        pos_y = screen_height - WIN_HEIGHT - MARGIN_BOTTOM
        root.geometry(f"{WIN_WIDTH}x{WIN_HEIGHT}+{pos_x}+{pos_y}")

        # Main frame layout
        frame = tk.Frame(root, bg=bg_color)
        frame.pack(fill="both", expand=True, padx=12, pady=10)

        # Status Dot / Badge Canvas
        canvas = tk.Canvas(frame, width=10, height=10, bg=bg_color, highlightthickness=0)
        canvas.pack(side="left", padx=(0, 10))
        canvas.create_oval(0, 0, 10, 10, fill=accent_color, outline="")

        # Text container
        text_frame = tk.Frame(frame, bg=bg_color)
        text_frame.pack(side="left", fill="both", expand=True)

        # Status Label (MUTED / UNMUTED)
        lbl_status = tk.Label(
            text_frame,
            text=status_text,
            fg=text_color,
            bg=bg_color,
            font=("Segoe UI", 9, "bold"),
            anchor="w"
        )
        lbl_status.pack(fill="x")

        # Volume Subtext (Shortened to prevent text wrapping/clipping)
        lbl_vol = tk.Label(
            text_frame,
            text=f"Level: {volume_pct}%",
            fg=sub_text_color,
            bg=bg_color,
            font=("Segoe UI", 8),
            anchor="w"
        )
        lbl_vol.pack(fill="x")

        # Smooth Fade-In Effect
        alpha = 0.0
        def fade_in():
            nonlocal alpha
            if alpha < 0.95:
                alpha += 0.15
                root.attributes("-alpha", alpha)
                root.after(15, fade_in)

        # Fade-Out Effect
        def fade_out():
            nonlocal alpha
            if alpha > 0.0:
                alpha -= 0.15
                root.attributes("-alpha", max(0.0, alpha))
                root.after(15, fade_out)
            else:
                root.destroy()

        fade_in()
        root.after(500, fade_out)
        root.mainloop()

    threading.Thread(target=_run, daemon=True).start()

def get_capture_endpoint_by_name(name_substr):
    enumerator = AudioUtilities.GetDeviceEnumerator()
    collection = enumerator.EnumAudioEndpoints(EDataFlow.eCapture.value, 1)
    count = collection.GetCount()
    for i in range(count):
        dev = collection.Item(i)
        wrapped = AudioUtilities.CreateDevice(dev)
        if wrapped and name_substr.lower() in wrapped.FriendlyName.lower():
            interface = dev.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
            return cast(interface, POINTER(IAudioEndpointVolume))
    return None

# Track state
is_muted = False

def toggle_mic():
    global is_muted
    CoInitialize()
    is_muted = not is_muted

    try:
        capture_vol = get_capture_endpoint_by_name(DEVICE_NAME_IDENTIFIER)
        if capture_vol:
            capture_vol.SetMute(1 if is_muted else 0, None)
            capture_vol.SetMasterVolumeLevelScalar(0.0 if is_muted else UNMUTED_VOLUME_SCALAR, None)

        current_scalar = capture_vol.GetMasterVolumeLevelScalar() if capture_vol else (0.0 if is_muted else UNMUTED_VOLUME_SCALAR)
        volume_pct = int(round(current_scalar * 100))

        status = "MUTED" if is_muted else "UNMUTED"
        print(f"[{time.strftime('%H:%M:%S')}] {status} - Volume: {volume_pct}%")
        show_osd(status, volume_pct, is_muted)
    except Exception as e:
        print(f"Error toggling microphone: {e}")

if __name__ == "__main__":
    print(f"Listening for [Pause] key to toggle '{DEVICE_NAME_IDENTIFIER}' mic...")
    keyboard.add_hotkey("pause", toggle_mic)
    keyboard.wait()