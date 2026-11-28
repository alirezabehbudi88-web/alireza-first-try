
from http.server import HTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
import json

# مسیر پوشه اصلی سایت
BASE_DIR = Path(__file__).resolve().parent

class WebsiteHandler(SimpleHTTPRequestHandler):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(BASE_DIR), **kwargs)

    # دریافت پیام فرم تماس
    def do_POST(self):

        if self.path != "/contact":
            self.send_error(404, "صفحه پیدا نشد")
            return

        try:
            length = int(self.headers.get("Content-Length", 0))

            if length <= 0 or length > 10000:
                self.send_error(400, "اطلاعات نامعتبر است")
                return

            data = self.rfile.read(length)
            message = json.loads(data.decode("utf-8"))

            name = str(message.get("name", "")).strip()
            email = str(message.get("email", "")).strip()
            text = str(message.get("message", "")).strip()

            if not name or not email or not text:
                self.send_json({
                    "success": False,
                    "message": "لطفاً تمام قسمت‌ها را پر کن."
                }, 400)
                return

            # ذخیره پیام در فایل
            file_path = BASE_DIR / "messages.jsonl"

            with open(file_path, "a", encoding="utf-8") as file:
                file.write(json.dumps({
                    "name": name,
                    "email": email,
                    "message": text
                }, ensure_ascii=False) + "\n")

            self.send_json({
                "success": True,
                "message": "پیامت با موفقیت ثبت شد!"
            })

        except (json.JSONDecodeError, UnicodeDecodeError):
            self.send_json({
                "success": False,
                "message": "اطلاعات ارسالی معتبر نیست."
            }, 400)

        except Exception:
            self.send_json({
                "success": False,
                "message": "مشکلی در سرور رخ داد."
            }, 500)

    # ارسال پاسخ JSON به مرورگر
    def send_json(self, data, status=200):
        response = json.dumps(data, ensure_ascii=False).encode("utf-8")

        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(response)))
        self.end_headers()
        self.wfile.write(response)


# اجرای سرور
server = HTTPServer(("127.0.0.1", 8000), WebsiteHandler)

print("سایت با موفقیت اجرا شد!")
print("آدرس سایت: http://127.0.0.1:8000")

try:
    server.serve_forever()
except KeyboardInterrupt:
    print("\nسرور متوقف شد.")
    server.server_close()
