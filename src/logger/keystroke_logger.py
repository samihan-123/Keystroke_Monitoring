from pynput import keyboard
import time

class KeystrokeLogger:
    def __init__(self, log_file, stop_flag):
        self.log_file = log_file
        self.stop_flag = stop_flag
        self.key_count = 0
        self.start_time = None

    def on_press(self, key):
        if self.start_time is None:
            self.start_time = time.time()

        if key == keyboard.Key.esc:
            self.stop_flag["stop"] = True
            return False

        try:
            key_data = key.char
        except AttributeError:
            key_data = f"[{key.name}]"

        with open(self.log_file, "a") as f:
            f.write(key_data)

        self.key_count += 1

    def start(self):
        with keyboard.Listener(on_press=self.on_press) as listener:
            listener.join()

    def summary(self):
        duration = 0
        if self.start_time:
            duration = int(time.time() - self.start_time)
        return {
            "total_keys": self.key_count,
            "duration_sec": duration
        }
    def start_logging(self):
        print("📝 Starting keystroke logging... (Press ESC to stop)")
        self.start()        
if __name__ == "__main__":
    stop_flag = {"stop": False}
    logger = KeystrokeLogger(log_file="logs/keyboard_log.txt", stop_flag=stop_flag)
    logger.start_logging()  
    summary = logger.summary()
    print(f"\n🗒️ Logged {summary['total_keys']} keys in {summary['duration_sec']} seconds."    )
    