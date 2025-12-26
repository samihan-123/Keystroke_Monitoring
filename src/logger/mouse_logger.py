from pynput import mouse
import time

class MouseLogger:
    def __init__(self, log_file, stop_flag):
        self.log_file = log_file
        self.stop_flag = stop_flag
        self.move_count = 0
        self.click_count = 0
        self.start_time = None

    def on_move(self, x, y):
        if self.stop_flag["stop"]:
            return False

        if self.start_time is None:
            self.start_time = time.time()

        with open(self.log_file, "a") as f:
            f.write(f"Move to ({x}, {y})\n")

        self.move_count += 1
        time.sleep(0.1)

    def on_click(self, x, y, button, pressed):
        if self.stop_flag["stop"]:
            return False

        if self.start_time is None:
            self.start_time = time.time()

        action = "Pressed" if pressed else "Released"
        with open(self.log_file, "a") as f:
            f.write(f"{action} {button} at ({x}, {y})\n")

        self.click_count += 1

    def start(self):
        with mouse.Listener(
            on_move=self.on_move,
            on_click=self.on_click
        ) as listener:
            listener.join()

    def summary(self):
        duration = 0
        if self.start_time:
            duration = int(time.time() - self.start_time)
        return {
            "total_moves": self.move_count,
            "total_clicks": self.click_count,
            "duration_sec": duration
        }
    def start_logging(self):
        print("📝 Starting mouse logging... (Press ESC to stop)")
        self.start()        
if __name__ == "__main__":
    stop_flag = {"stop": False}
    logger = MouseLogger(log_file="logs/mouse_log.txt", stop_flag=stop_flag)
    logger.start_logging()  
    summary = logger.summary()
    print(f"\n🗒️ Logged {summary['total_moves']} moves and {summary['total_clicks']} clicks in {summary['duration_sec']} seconds."   )
    