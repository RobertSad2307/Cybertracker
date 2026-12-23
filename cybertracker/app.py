# -*- coding: utf-8 -*-
"""CyberTracker — трекер прогресса по плану кибербезопасности.
Только стандартная библиотека Python. Порт 8010."""
import json, os, sqlite3, socket, sys, threading, urllib.parse, base64, secrets, hashlib
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PORT = int(os.environ.get("PORT", "8010"))
HERE = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(HERE, "progress.db")
DATA_PATH = os.path.join(HERE, "lessons_db.json")
CONTENT_PATH = os.path.join(HERE, "lesson_content.json")
AUTH_PATH = os.path.join(HERE, "auth.json")

with open(DATA_PATH, encoding="utf-8") as f:
    LESSONS = json.load(f)

try:
    with open(CONTENT_PATH, encoding="utf-8") as f:
        LESSON_CONTENT = json.load(f)
except Exception:
    LESSON_CONTENT = {}

# ---------- auth ----------
def _hash(pw, salt):
    return hashlib.sha256((salt + pw).encode("utf-8")).hexdigest()

def load_auth():
    try:
        with open(AUTH_PATH, encoding="utf-8") as f:
            a = json.load(f)
            if a.get("password_hash") and a.get("salt"):
                return a
    except Exception:
        pass
    return None

def save_auth(user, pw):
    salt = secrets.token_hex(16)
    a = {"user": user, "salt": salt, "password_hash": _hash(pw, salt)}
    with open(AUTH_PATH, "w", encoding="utf-8") as f:
        json.dump(a, f, ensure_ascii=False, indent=2)
    return a

AUTH = load_auth()

def init_auth_from_env():
    """Если задана переменная окружения CT_PASSWORD — авторизоваться по ней.
    Нужно на хостингах (Botkeep и т.п.), где нет интерактивной консоли."""
    global AUTH
    env_pw = os.environ.get("CT_PASSWORD", "").strip()
    if not env_pw:
        return
    a = load_auth()
    if a is None:
        # Пароль ещё не сохранён — создаём запись прямо сейчас
        AUTH = save_auth("admin", env_pw)
        print("Пароль установлен из переменной окружения CT_PASSWORD.")
    else:
        # Файл уже есть — проверим, совпадает ли CT_PASSWORD с текущим паролем.
        # Если нет — обновим пароль, чтобы env всегда был источником истины.
        if check_auth("Basic " + base64.b64encode(b"admin:" + env_pw.encode()).decode()):
            pass  # пароль уже совпадает
        else:
            AUTH = save_auth("admin", env_pw)
            print("Пароль обновлён из переменной окружения CT_PASSWORD.")

def check_auth(header):
    if not AUTH:
        return True
    if not header:
        return False
    try:
        scheme, _, b64 = header.partition(" ")
        if scheme.lower() != "basic":
            return False
        user, _, pw = base64.b64decode(b64).decode("utf-8").partition(":")
    except Exception:
        return False
    return user == AUTH["user"] and _hash(pw, AUTH["salt"]) == AUTH["password_hash"]

# ---------- storage ----------
_lock = threading.Lock()

def db():
    c = sqlite3.connect(DB_PATH)
    c.execute("""CREATE TABLE IF NOT EXISTS state(
        key TEXT PRIMARY KEY, val TEXT)""")
    c.commit()
    return c

def get_state():
    with _lock, db() as c:
        rows = c.execute("SELECT key,val FROM state").fetchall()
    st = {"quiz": {}, "practice": {}, "typing_done": 0, "typing_best_wpm": 0, "points": 0}
    for k, v in rows:
        if k == "quiz":
            st["quiz"] = json.loads(v)
        elif k == "practice":
            st["practice"] = json.loads(v)
        elif k == "typing_done":
            st["typing_done"] = int(v)
        elif k == "typing_best_wpm":
            st["typing_best_wpm"] = int(v)
        elif k == "points":
            st["points"] = int(v)
    return st

def set_state(key, val):
    with _lock, db() as c:
        c.execute("INSERT OR REPLACE INTO state(key,val) VALUES(?,?)", (key, str(val)))
        c.commit()

# ---------- scoring ----------
YES_PREFIX = ("верно",)
NEG_PREFIX = ("неверно", "опасное", "зависит")

def score_tf(verdict, key):
    """Оценка классического верно/частично/неверно."""
    v = (verdict or "").strip().lower()
    if v.startswith(NEG_PREFIX):
        return key == "n"
    if v.startswith(YES_PREFIX):
        return key == "y"
    return key == "p"

def score_mc(ans, key):
    """Оценка MC: key — индекс выбранного варианта или '-' если пропущен."""
    try:
        return int(key) == ans
    except (ValueError, TypeError):
        return False

def question_correct(q, key):
    """Универсальная оценка любого типа вопроса."""
    if q.get("type") == "mc":
        return score_mc(q["ans"], key)
    return score_tf(q["verdict"], key)

def lesson_points(L):
    st = get_state()
    quiz = st["quiz"].get(str(L["id"]), [])
    correct = 0
    for i, q in enumerate(L["quiz"]):
        if i < len(quiz) and question_correct(q, quiz[i]):
            correct += 1
    pts = correct * 10
    prac = st["practice"].get(str(L["id"]), [])
    done = sum(1 for i in range(len(L["practice"])) if i in prac)
    pts += done * 5
    return pts, correct

# ---------- handlers ----------
def overview():
    st = get_state()
    out = []
    for L in LESSONS:
        pts, correct = lesson_points(L)
        nq = len(L["quiz"])
        pct = round(100 * correct / nq) if nq else 0
        prac = st["practice"].get(str(L["id"]), [])
        out.append({
            "id": L["id"], "module": L["module"], "title": L["title"],
            "time": L.get("time", ""), "nq": nq, "correct_once": correct,
            "pct_quiz": pct, "practice_total": len(L["practice"]),
            "practice_done": len(set(prac)), "points": pts,
        })
    return out

def lan_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))
        return s.getsockname()[0]
    except Exception:
        try:
            return socket.gethostbyname(socket.gethostname())
        except Exception:
            return "127.0.0.1"
    finally:
        s.close()

def parse_qs(qs):
    return urllib.parse.parse_qs(qs or "")

class H(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def send_json(self, obj, code=200):
        body = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def send_file(self, path, ctype):
        try:
            with open(path, "rb") as f:
                body = f.read()
            self.send_response(200)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store, must-revalidate")
            self.send_header("Pragma", "no-cache")
            self.end_headers()
            self.wfile.write(body)
        except OSError:
            self.send_error(404)

    def do_GET(self):
        u = urllib.parse.urlparse(self.path)
        q = parse_qs(u.query)
        route = u.path

        if not check_auth(self.headers.get("Authorization")):
            self.send_response(401)
            self.send_header("WWW-Authenticate", 'Basic realm="CyberTracker"')
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            msg = "Требуется пароль.\n" if AUTH else ""
            self.end_headers()
            self.wfile.write(msg.encode("utf-8"))
            return

        if route in ("/", "/index.html"):
            self.send_file(os.path.join(HERE, "index.html"), "text/html; charset=utf-8")
        elif route == "/api/lessons":
            self.send_json(overview())
        elif route == "/api/lesson":
            lid = int((q.get("id") or ["0"])[0])
            L = next((x for x in LESSONS if x["id"] == lid), None)
            if not L:
                self.send_json({"error": "not found"}, 404); return
            st = get_state()
            prac = st["practice"].get(str(lid), [])
            # send practice with _done flags
            prac_out = []
            for i, p in enumerate(L["practice"]):
                prac_out.append({"text": p, "done": i in prac})
            # quiz: tf questions без ответов; mc questions с opts, без ans
            quiz_out = []
            for x in L["quiz"]:
                if x.get("type") == "mc":
                    quiz_out.append({"type": "mc", "q": x["q"], "opts": x["opts"]})
                else:
                    quiz_out.append({"type": "tf", "statement": x["statement"]})
            # полный текст главы из учебника (если есть)
            content = LESSON_CONTENT.get(str(lid))
            self.send_json({
                "id": L["id"], "module": L["module"], "module_name": L["module_name"],
                "title": L["title"], "time": L.get("time", ""), "goal": L.get("goal", ""),
                "topics": L["topics"], "cheatsheet": L["cheatsheet"],
                "practice": prac_out, "quiz": quiz_out, "resources": L["resources"],
                "content": content,
            })
        elif route == "/api/submit":
            lid = int((q.get("id") or ["0"])[0])
            a = (q.get("a") or [""])[0]
            L = next((x for x in LESSONS if x["id"] == lid), None)
            if not L:
                self.send_json({"error": "not found"}, 404); return
            keys = a.split(",") if a else []
            st = get_state()
            prev = st["quiz"].get(str(lid), [])
            # keep best per question (only mark correct ones, never lose a won point)
            best = list(prev)
            results = []
            earned = 0
            for i, question in enumerate(L["quiz"]):
                key = keys[i] if i < len(keys) else "-"
                correct = question_correct(question, key)
                if question.get("type") == "mc":
                    results.append({"i": i, "correct": correct,
                                    "type": "mc",
                                    "ans": question["ans"],
                                    "why": question["why"]})
                else:
                    results.append({"i": i, "correct": correct,
                                    "type": "tf",
                                    "verdict": question["verdict"],
                                    "explanation": question["explanation"]})
                if correct and (i >= len(best) or not question_correct(question, best[i])):
                    # record won
                    while len(best) <= i:
                        best.append("-")
                    best[i] = key
            # award: count newly-correct vs previous
            old_correct = sum(1 for i, qq in enumerate(L["quiz"]) if i < len(prev) and question_correct(qq, prev[i]))
            new_correct = sum(1 for r in results if r["correct"])
            earned = max(0, (new_correct - old_correct)) * 10
            set_state("quiz", json.dumps({**st["quiz"], str(lid): best}))
            self.send_json({"results": results, "correct": new_correct,
                            "total": len(L["quiz"]), "earned": earned})
        elif route == "/api/practice":
            lid = int((q.get("id") or ["0"])[0])
            idx = int((q.get("idx") or ["-1"])[0])
            L = next((x for x in LESSONS if x["id"] == lid), None)
            if not L or idx < 0 or idx >= len(L["practice"]):
                self.send_json({"error": "bad idx"}, 400); return
            st = get_state()
            prac = list(st["practice"].get(str(lid), []))
            if idx in prac:
                prac.remove(idx)
                earned = 0
            else:
                prac.append(idx)
                earned = 5
            st["practice"][str(lid)] = sorted(set(prac))
            set_state("practice", json.dumps({k: sorted(set(v)) for k, v in st["practice"].items()}))
            self.send_json({"done": idx in st["practice"][str(lid)], "earned": earned})
        elif route == "/api/typing":
            try:
                wpm = int(float((q.get("wpm") or ["0"])[0]))
                chars = int(float((q.get("chars") or ["0"])[0]))
            except ValueError:
                wpm = chars = 0
            st = get_state()
            earned = 0
            if chars >= 20:
                st["typing_done"] = st.get("typing_done", 0) + 1
                if wpm > st.get("typing_best_wpm", 0):
                    st["typing_best_wpm"] = wpm
                earned = 2
                set_state("typing_done", st["typing_done"])
                set_state("typing_best_wpm", st["typing_best_wpm"])
            self.send_json({"earned": earned, "typing_done": st.get("typing_done", 0),
                            "best_wpm": st.get("typing_best_wpm", 0)})
        elif route == "/api/reset":
            set_state("quiz", "{}"); set_state("practice", "{}")
            set_state("typing_done", 0); set_state("typing_best_wpm", 0)
            self.send_json({"ok": True})
        elif route == "/api/lan":
            ip = lan_ip()
            self.send_json({"ip": ip, "url": "http://%s:%d" % (ip, PORT)})
        else:
            self.send_error(404)

def setup_auth_interactive():
    global AUTH
    if AUTH:
        return
    print("Первый запуск. Задай пароль для доступа (логин: admin).")
    print("Оставь пустым, чтобы работать без пароля (только локально).\n")
    try:
        pw = input("Пароль (не отображается при вводе): ").strip()
        pw2 = input("Повтори пароль: ").strip()
    except Exception:
        pw = pw2 = ""
    if pw and pw == pw2:
        AUTH = save_auth("admin", pw)
        print("Пароль установлен. Логин: admin")
    else:
        print("Пароль не установлен — доступ без авторизации.")

def main():
    init_auth_from_env()
    setup_auth_interactive()
    print("=" * 56)
    print("  CyberTracker запущен.")
    print("  На этом ПК:      http://localhost:%d" % PORT)
    print("  С телефона:       http://%s:%d" % (lan_ip(), PORT))
    if AUTH:
        print("  Логин: admin (пароль при вводе)")
    print("  Остановить: закрой это окно или Ctrl+C")
    print("=" * 56)
    srv = ThreadingHTTPServer(("0.0.0.0", PORT), H)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("\nОстановлено.")

if __name__ == "__main__":
    main()
