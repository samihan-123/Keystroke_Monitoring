import threading
import os
from colorama import Fore, Style, init

from logger.keystroke_logger import KeystrokeLogger
from logger.mouse_logger import MouseLogger
from security.encryptor import LogEncryptor
from detector.keylogger_detector import KeyloggerDetector

# Initialize colorama
init(autoreset=True)

# Log file paths
KEYBOARD_LOG = "logs/keyboard_log.txt"
MOUSE_LOG = "logs/mouse_log.txt"
ENCRYPTED_LOG = "logs/encrypted_logs.dat"

def main():
    print(f"{Fore.CYAN}\n🔐 Keystroke & Mouse Monitoring System (Educational)\n{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}⚠️  Ethical Notice: Run only with explicit consent!\n{Style.RESET_ALL}")

    # Shared stop flag for ESC key
    stop_flag = {"stop": False}

    # Initialize loggers
    keyboard_logger = KeystrokeLogger(KEYBOARD_LOG, stop_flag)
    mouse_logger = MouseLogger(MOUSE_LOG, stop_flag)

    # Run keyboard & mouse listeners in parallel threads
    keyboard_thread = threading.Thread(target=keyboard_logger.start)
    mouse_thread = threading.Thread(target=mouse_logger.start)

    keyboard_thread.start()
    mouse_thread.start()

    # Wait until ESC is pressed
    keyboard_thread.join()
    mouse_thread.join()

    # Show logging summary
    kb_summary = keyboard_logger.summary()
    mouse_summary = mouse_logger.summary()

    print(f"\n{Fore.GREEN}📝 Logging Summary:{Style.RESET_ALL}")
    print(f"- Total keys pressed: {kb_summary['total_keys']}")
    print(f"- Total mouse movements: {mouse_summary['total_moves']}")
    print(f"- Total mouse clicks: {mouse_summary['total_clicks']}")
    print(f"- Logging duration: {kb_summary['duration_sec']} sec")

    # Encrypt logs
    print(f"\n{Fore.CYAN}📁 Encrypting logs...{Style.RESET_ALL}")
    encryptor = LogEncryptor()

    if os.path.exists(KEYBOARD_LOG):
        encryptor.encrypt_file(KEYBOARD_LOG, ENCRYPTED_LOG)
        os.remove(KEYBOARD_LOG)

    if os.path.exists(MOUSE_LOG):
        encryptor.encrypt_file(MOUSE_LOG, ENCRYPTED_LOG)
        os.remove(MOUSE_LOG)

    print(f"{Fore.GREEN}🗑️ Plaintext log files removed.{Style.RESET_ALL}")

    # Run detection module
    print(f"\n{Fore.MAGENTA}🚨 Running keylogger detection module...{Style.RESET_ALL}")
    detector = KeyloggerDetector()
    detector.scan()

    print(f"\n{Fore.CYAN}✅ Program finished safely.{Style.RESET_ALL}")

if __name__ == "__main__":
    main()
