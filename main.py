import sys
import argparse
from plyer import notification
 
 
def send_notify(title: str, message: str) -> None:
    notification.notify(
        title=title,
        message=message,
        timeout=3,  # 通知停留时间（秒），可按需调整
    )
 
 
def main() -> None:
    parser = argparse.ArgumentParser(description="Send desktop notification.")
    parser.add_argument("message", nargs="+", help="Notification message")
    parser.add_argument("--title", default="Claude Code 通知", help="Notification title")
    args = parser.parse_args()
 
    message = " ".join(args.message)
    send_notify(args.title, message)
 
 
if __name__ == "__main__":
    main()