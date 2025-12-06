# Yolo AI aim assist

**Yolo AI aim assist** is a powerful AI-based aiming assistant for games, featuring a sleek GUI, hardware integration, AI detection, and licensing/anti-debug protections.

---

## Features

* **AI-Assisted Aiming:** Detects targets using YOLO/ONNX models and moves the mouse with smooth, human-like paths.
* **Custom Overlay:** FOV, boxes, tracers, and points drawn in real-time.
* **Mouse Control:** Supports Windows API, HID devices, and USB controllers with smoothing and recoil compensation.
* **GUI & Settings:** Skinnable PyQt5 interface, hotkeys, sliders, and color pickers.
* **License Protection:** KeyAuth integration with offline license storage (`license.EthernalAI`).
* **Anti-Debugging:** Detects blacklisted processes and prevents tampering.

---

## Installation

1. **Install Dependencies**
   Run the batch script to set up required Python packages:

```bash
Req.bat
```

2. **Verify Assets**
   Ensure `config.json`, AI models, and icons are present.

3. **Launch Application**
   Run the main program:

```bash
python Venza.py
```

---

## Configuration

All settings are stored in `config.json`:

* **Fov_Size:** Detection field of view
* **Confidence:** Target detection threshold
* **Strength / ADS_Strength:** Mouse movement smoothing
* **Aim_Bone:** Target bone selection (`Head`, `Neck`, `Torso`, `Nearest`)
* **Hotkeys:** Activate/deactivate aimbot or overlay
* **Overlay Options:** FOV, boxes, tracers, points, and colors
* **AI_Model:** AI detection model file (`.pt` or `.onnx`)

> Modify `config.json` carefully. Changes are saved automatically.

---

## File Overview

| File                 | Purpose                                                          |
| -------------------- | ---------------------------------------------------------------- |
| `Venza.py`           | Core application (GUI, AI, overlay, license, protection)         |
| `hid_mouse.py`       | Low-level mouse control via Windows API with human-like movement |
| `license.EthernalAI` | Stores offline license key                                       |
| `obfuscate.py`       | Obfuscates Python scripts for distribution                       |
| `Req.bat`            | Installs Python dependencies                                     |
| `config.json`        | Stores user and system settings                                  |
| `.pyc` files         | Compiled bytecode of `hid_mouse.py` for faster loading           |

---

## Usage Example

```python
from hid_mouse import MouseInstruct

mi = MouseInstruct()
mi.move_mouse(10, 15)        # Move mouse by 10,15 pixels
mi.click_mouse()             # Simulate left click
mi.human_like_move(100, 50)  # Move mouse with human-like jitter
```

---

## License

Yolo AI aim assist uses **KeyAuth** for license validation. Offline license keys are stored in `license.EthernalAI`. Ensure your key is valid to access the software.

---

## Getting Started

1. Run `Req.bat` to install dependencies.
2. Ensure `config.json` and AI models are in place.
3. Launch `Venza.py` to start the AI assistant.
