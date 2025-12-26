# 🔐 Keystroke & Mouse Monitoring System (Educational)

An **ethical input monitoring tool** built in Python to capture **keyboard and mouse activity** for educational purposes.  
The project demonstrates **system-level input monitoring, secure log handling, and basic threat detection**, making it perfect for **cybersecurity portfolios**.  

---

## 🎥 Demo

![Keystroke & Mouse Monitoring Demo](assets/demo.gif)

---

## ⚡ Features

### Keyboard Logging
- Captures all keystrokes in real-time
- Logs special keys like Enter, Space, Shift in readable format
- Counts **total keys pressed**
- Stops logging with **ESC key**

### Mouse Logging
- Captures mouse movements and clicks
- Counts **total mouse movements** and **clicks**
- Stops logging with **ESC key**

### Logging Summary
After pressing **ESC**, the program prints a summary:
- Total keys pressed  
- Total mouse movements  
- Total mouse clicks  
- Duration of session  



### Encryption
- Logs are automatically **encrypted** using `cryptography`
- Encrypted file: `encrypted_logs.dat`
- Plaintext logs are removed automatically
- Encryption key is stored securely and **not shared on GitHub**

### Keylogger Detection
- Scans running processes for suspicious keywords:
  - `keylog`, `keyboard`, `hook`, `logger`, `pynput`
- Prints alerts if suspicious processes are found
- Demonstrates **defensive cybersecurity awareness**

### Interactive Terminal
- Uses `colorama` for **colored terminal output**
- Clear, readable interface for demos

---

## 🛠 Tech Stack

- **Python 3.12+**
- Libraries:
  - `pynput` → Keyboard & mouse monitoring
  - `cryptography` → Log encryption
  - `psutil` → Detect suspicious processes
  - `colorama` → Terminal colors

---

## 📁 Folder Structure

Keystroke_Monitoring/
│
├── src/
│ ├── main.py # Main program
│ ├── logger/
│ │ ├── keystroke_logger.py # Keyboard logger
│ │ └── mouse_logger.py # Mouse logger
│ ├── security/
│ │ └── encryptor.py # Encryptor for logs
│ └── detector/
│ └── keylogger_detector.py # Suspicious process detector
│
├── logs/ # Stores temporary logs (empty on GitHub)
│ └── .gitkeep
├── assets/ # Demo GIF
│ └── demo.gif
├── requirements.txt
├── .gitignore
└── README.md


---

## ⚙️ How to Run

1. Clone the repository:

```bash
git clone <your-github-repo-url>
cd Keystroke_Monitoring


Install dependencies:

pip install -r requirements.txt


Run the project:

python src/main.py