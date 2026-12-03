# Logitech G430 Mute Hotkey Utility & OSD

A lightweight Python background utility that toggles your Logitech G430 microphone mute state and `0%` / `98%` volume level via the **`Pause`** key, accompanied by a modern, dark-themed on-screen display (OSD) notification.

## Features
* **Global Hotkey Listener:** Hooks into the `Pause` key globally, even while gaming or working in full-screen apps.
* **Precise Audio Control:** Interacts directly with Windows Core Audio endpoints via `pycaw` to handle hardware muting and volume scaling.
* **Modern OSD Popup:** Displays a sleek, borderless, dark-mode status indicator (`MUTED` / `UNMUTED`) with live volume percentage readouts and smooth fade transitions.
* **Resolution Independent:** Dynamically calculates positioning in the bottom-right corner of your primary display at runtime.

---

## Prerequisites & Installation

Make sure you have Python 3.10+ installed on Windows, then install the required dependencies:

```bash
pip install pycaw comtypes keyboard
```

---

## Building the Executable (`.exe`)

To compile the script into a standalone background executable using PyInstaller:

1. Install PyInstaller (using the user scope if globally locked):
   ```bash
   python -m pip install --user --upgrade pyinstaller
   ```
2. Build the single-file background executable:
   ```bash
   python -m PyInstaller --noconsole --onefile micmute.py
   ```
3. Find your finished binary inside the newly generated **`dist/`** folder (`dist/micmute.exe`).

---

## Configuring Automatic Startup

To ensure your mute utility is always active when you boot your PC, configure automatic startup using **both** a Startup folder shortcut and a Task Scheduler task:

1. **Startup Folder Method:**
   * Press **`Win + R`**, type `shell:startup`, and press **Enter**.
   * Right-click `dist\micmute.exe`, select **Create shortcut**, and place it inside this folder.
2. **Task Scheduler (Resource Manager) Method:**
   * Open **Task Scheduler** (`taskschd.msc`) and create a task targeting `dist\micmute.exe` configured to run upon user logon.

> **Startup Delay Note:** 
> Utilizing both startup methods simultaneously ensures reliable launching upon boot, though both instances will initialize concurrently. Expect a **1 to 2-minute initialization delay** immediately following desktop login before the `Pause` hotkey and OSD become fully responsive.

## Configuring Automatic Startup with Administrator Privileges

To ensure your mute utility runs automatically at startup with the elevated privileges required to hook global keys inside full-screen games, use Task Scheduler:

   * Press Win + R, type taskschd.msc, and press Enter to open Task Scheduler.

   * Click Create Task... in the right-hand action panel.

   * General Tab:

        Name your task (e.g., MicMuteUtility).

        Select Run only when user is logged on (this ensures the tkinter OSD can render visually on your active desktop).

        Check Run with highest privileges.

        Set "Configure for:" to Windows 10 / 11.

   * Triggers Tab:

      *  Click New..., set "Begin the task" to At log on, and click OK.

   * Actions Tab:

       * Click New..., ensure Action is set to Start a program.

      *  Program/script: <your path to .exe>

      *  Start in (optional): <your path to the folder containing .exe>

      *  Click OK.

   * Conditions Tab:

      *  Uncheck Start the task only if the computer is on AC power.

   * Click OK to save the task (enter your Windows credentials if prompted).

   > ** Startup Behavior Note:**
   > Upon logging into Windows, the Task Scheduler triggers the primary elevated instance automatically. A secondary helper or bootloader process may initialize shortly after (~30 seconds) as dependencies resolve, after which the hotkey and OSD will be fully active and responsive across all applications and full-screen games.
---

## Troubleshooting & Git Cleanliness

* **Stopping or Updating the App:** Because the app runs silently in the background (`--noconsole`), open **Task Manager** (`Ctrl + Shift + Esc`), locate **`micmute.exe`** under *Background processes* or *Details*, and click **End task** before rebuilding or replacing the `.exe`.
* **Git Ignore Setup:** To keep build artifacts and temporary PyInstaller caches out of version control, ensure your `.gitignore` includes:
  ```gitignore
  build/
  dist/
  *.spec
  __pycache__/
  .venv/
  ```