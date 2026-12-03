# MicMute Hotkey Utility (ai generated)

A lightweight, background Windows utility written in Python that toggles your microphone's mute state and input volume (`0%` / `98%`) using the **`Pause`** key, displaying a sleek, data-driven On-Screen Display (OSD) overlay in the bottom-right corner of your primary monitor.

---

## Prerequisites

* **Python 3.10+** installed on Windows
* Required Python dependencies:
  ```bash
  pip install pycaw keyboard comtypes pyinstaller
  ```

---

## Running from Source

To test or run the script directly via Python:

```bash
python micmute.py
```

* Press **`Pause`** to toggle between **MUTED (`0%`)** and **UNMUTED (`98%`)**.
* Note: You can adjust `DEVICE_NAME_IDENTIFIER`, `UNMUTED_VOLUME_SCALAR`, and window margins at the top of `micmute.py`.

---

## Building the Standalone Executable (`.exe`)

To package the script into a single background executable with no console window:

1. Open your terminal or Command Prompt inside the project directory (`C:\Users\johnr\Documents\Git\mute hot key`).
2. Run PyInstaller as a Python module (this avoids Windows `PATH` issues):
   ```bash
   python -m PyInstaller --noconsole --onefile micmute.py
   ```
3. Once complete, navigate to the newly created **`dist/`** folder. Your standalone **`micmute.exe`** will be inside.

---

## Auto-Start with Windows

To have the utility launch automatically whenever you log in:

1. Press **`Win + R`**, type `shell:startup`, and press **Enter**.
2. Right-click **`dist\micmute.exe`** and select **Create shortcut**.
3. Move the newly created shortcut into the **Startup** folder.

---

## Troubleshooting & Tips

* **Hotkeys in Fullscreen Games:** If a game running with elevated privileges blocks the `Pause` key from triggering, right-click `micmute.exe` (or its Startup shortcut), go to **Properties > Compatibility**, and check **Run this program as an administrator**.
* **Stopping or Updating the App:** Because the app runs silently in the background (`--noconsole`), open **Task Manager** (`Ctrl + Shift + Esc`), locate **`micmute.exe`** under *Background processes*, and click **End task** before rebuilding or replacing the `.exe`.
* **Git Cleanliness:** Add `build/`, `dist/`, and `*.spec` to your `.gitignore` file so compiled binaries aren't committed to version control.
