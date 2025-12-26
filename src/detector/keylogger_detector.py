import psutil

class KeyloggerDetector:
    def __init__(self):
        self.keywords = ["keylog", "keyboard", "hook", "logger", "pynput"]

    def scan(self):
        print("🔍 Scanning running processes...")

        found = False
        for process in psutil.process_iter(['pid', 'name']):
            try:
                name = process.info['name'].lower()
                for word in self.keywords:
                    if word in name:
                        print(f"⚠️ Suspicious process: {name} (PID {process.info['pid']})")
                        found = True
            except:
                pass

        if not found:
            print("✅ No suspicious keylogging processes detected.")
    def scan_processes(self):
        self.scan() 
if __name__ == "__main__":
    detector = KeyloggerDetector()
    detector.scan_processes()   
    