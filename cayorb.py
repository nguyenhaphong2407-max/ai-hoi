import requests, time, json, random, os, re, base64, threading
from datetime import datetime, timezone
from typing import Optional
from dataclasses import dataclass, field
from rich.console import Console
from rich.prompt import Prompt
from rich.align import Align
from rich.text import Text
from rich.live import Live
from rich.table import Table
from rich.panel import Panel
from rich.progress_bar import ProgressBar

console = Console()
API_BASE = "https://discord.com/api/v9"
POLL_INTERVAL = 30
HEARTBEAT_INTERVAL = 20
AUTO_ACCEPT = True

SUPPORTED_TASKS = ["WATCH_VIDEO", "PLAY_ON_DESKTOP", "STREAM_ON_DESKTOP", "PLAY_ACTIVITY", "WATCH_VIDEO_ON_MOBILE", "PLAY_ACTIVITY_ON_DESKTOP", "STREAM_ACTIVITY", "PLAY_GAME", "WATCH_STREAM", "VOICE_CHAT"]
UNSUPPORTED_TASKS = ["ACHIEVEMENT_IN_ACTIVITY", "INVITE_FRIENDS", "SHARE_GAME", "ACHIEVEMENT"]
STATE_LOCK = threading.RLock()
STATE: dict = {}   # key -> QuestEntry
LOG_LINES: list = []
LOG_MAX = 200


@dataclass
class QuestEntry:
    key: str                
    token_name: str
    quest_id: str
    name: str
    task_type: str
    needed: int
    done: float = 0.0
    status: str = "QUEUED"  # QUEUED | ENROLLING | RUNNING | DONE | FAILED
    note: str = ""
    started_at: float = field(default_factory=time.time)
    finished_at: Optional[float] = None

    @property
    def pct(self) -> float:
        if self.needed <= 0:
            return 100.0
        return min(100.0, (self.done / self.needed) * 100.0)


def state_upsert(entry: QuestEntry):
    with STATE_LOCK:
        STATE[entry.key] = entry


def state_update(key: str, **kwargs):
    with STATE_LOCK:
        e = STATE.get(key)
        if not e:
            return
        for k, v in kwargs.items():
            setattr(e, k, v)


def log(prefix, msg, level="info"):
    with STATE_LOCK:
        LOG_LINES.append((time.time(), level, prefix, msg))
        if len(LOG_LINES) > LOG_MAX:
            del LOG_LINES[: len(LOG_LINES) - LOG_MAX]
def fetch_latest_build_number() -> int:
    FALLBACK = 504649
    try:
        ua = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/128.0.0.0 Safari/537.36"
        r = requests.get("https://discord.com/app", headers={"User-Agent": ua}, timeout=15)
        scripts = re.findall(r'/assets/([a-f0-9]+)\.js', r.text)
        if not scripts:
            return FALLBACK
        for asset_hash in scripts[-5:]:
            ar = requests.get(f"https://discord.com/assets/{asset_hash}.js", headers={"User-Agent": ua}, timeout=15)
            m = re.search(r'buildNumber["\s:]+["\s]*(\d{5,7})', ar.text)
            if m:
                return int(m.group(1))
        return FALLBACK
    except Exception:
        return FALLBACK


def make_super_properties(build_number: int) -> str:
    obj = {
        "os": "Windows", "browser": "Discord Client", "release_channel": "stable",
        "client_version": "1.0.9175", "os_version": "10.0.26100", "os_arch": "x64",
        "app_arch": "x64", "system_locale": "en-US",
        "browser_user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) discord/1.0.9175 Chrome/128.0.6613.186 Electron/32.2.7 Safari/537.36",
        "client_build_number": build_number, "native_build_number": 59498,
    }
    return base64.b64encode(json.dumps(obj).encode()).decode()


class DiscordAPI:
    def __init__(self, token: str, build_number: int):
        self.token = token
        self.session = requests.Session()
        ua = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) discord/1.0.9175 Chrome/128.0.6613.186 Electron/32.2.7 Safari/537.36"
        sp = make_super_properties(build_number)
        self.session.headers.update({
            "Authorization": token, "Content-Type": "application/json",
            "User-Agent": ua, "X-Super-Properties": sp,
            "Origin": "https://discord.com", "Referer": "https://discord.com/channels/@me",
        })
        self.name = "Token"

    def get(self, path: str, **kwargs):
        return self.session.get(f"{API_BASE}{path}", **kwargs)

    def post(self, path: str, payload: Optional[dict] = None, **kwargs):
        return self.session.post(f"{API_BASE}{path}", json=payload, **kwargs)

    def validate_token(self) -> bool:
        try:
            r = self.get("/users/@me")
            if r.status_code == 200:
                self.name = r.json().get("username", "?")
                log(self.name, "Login OK", "ok")
                return True
            return False
        except Exception:
            return False
def _get(d: Optional[dict], *keys):
    if d is None:
        return None
    for k in keys:
        if k in d:
            return d[k]
    return None


def get_task_config(quest: dict):
    return _get(quest.get("config", {}), "taskConfig", "task_config", "taskConfigV2", "task_config_v2")


def get_quest_name(quest: dict) -> str:
    cfg = quest.get("config", {})
    msgs = cfg.get("messages", {})
    name = _get(msgs, "questName", "quest_name") or _get(msgs, "gameTitle", "game_title")
    return name.strip() if name else f"Quest#{quest.get('id', '?')}"


def get_expires_at(quest: dict):
    return _get(quest.get("config", {}), "expiresAt", "expires_at")


def get_user_status(quest: dict) -> dict:
    return _get(quest, "userStatus", "user_status") or {}


def is_completable(quest: dict) -> bool:
    expires = get_expires_at(quest)
    if expires:
        try:
            if datetime.fromisoformat(expires.replace("Z", "+00:00")) <= datetime.now(timezone.utc):
                return False
        except Exception:
            pass
    tc = get_task_config(quest)
    if not tc or "tasks" not in tc:
        return False
    return any(
        t in SUPPORTED_TASKS or tc["tasks"][t] is not None
        for t in tc["tasks"] if t not in UNSUPPORTED_TASKS
    )


def is_enrolled(quest: dict) -> bool:
    return bool(_get(get_user_status(quest), "enrolledAt", "enrolled_at"))


def is_completed(quest: dict) -> bool:
    return bool(_get(get_user_status(quest), "completedAt", "completed_at"))


def get_task_type(quest: dict) -> Optional[str]:
    tc = get_task_config(quest)
    if not tc or "tasks" not in tc:
        return None
    for t in SUPPORTED_TASKS:
        if tc["tasks"].get(t) is not None:
            return t
    return next(
        (t for t, val in tc["tasks"].items() if t not in UNSUPPORTED_TASKS and val is not None),
        None,
    )


def is_unsupported(quest: dict) -> bool:
    tc = get_task_config(quest)
    return any(t in UNSUPPORTED_TASKS for t in tc["tasks"]) if (tc and "tasks" in tc) else True


def get_seconds_needed(quest: dict) -> int:
    tc = get_task_config(quest)
    t = get_task_type(quest)
    return tc["tasks"][t].get("target", 0) if (tc and t) else 0


def get_seconds_done(quest: dict) -> float:
    t = get_task_type(quest)
    if not t:
        return 0
    val = get_user_status(quest).get("progress", {}).get(t, {}).get("value", 0)
    return float(val.get("value", 0) if isinstance(val, dict) else val) if val else 0


def get_enrolled_at(quest: dict):
    return _get(get_user_status(quest), "enrolledAt", "enrolled_at")

class QuestAutocompleter:
    def __init__(self, api: DiscordAPI):
        self.api = api
        self.active_threads = {}   # quest_id -> thread
        self.done_ids = set()

    def fetch_quests(self) -> list:
        try:
            r = self.api.get("/quests/@me")
            if r.status_code == 200:
                data = r.json()
                return data.get("quests", []) if isinstance(data, dict) else (data if isinstance(data, list) else [])
            elif r.status_code == 429:
                time.sleep(r.json().get("retry_after", 10))
                return self.fetch_quests()
            return []
        except Exception:
            return []

    def enroll_quest(self, quest: dict) -> bool:
        qid = quest["id"]
        r = self.api.post(f"/quests/{qid}/enroll", {
            "location": 11, "is_targeted": False,
            "metadata_raw": None, "metadata_sealed": None,
            "traffic_metadata_raw": quest.get("traffic_metadata_raw"),
            "traffic_metadata_sealed": quest.get("traffic_metadata_sealed"),
        })
        if r.status_code in (200, 201, 204):
            log(self.api.name, f"Nhận Quest: {get_quest_name(quest)}", "ok")
            return True
        return False
    def complete_video(self, quest: dict):
        qid = quest["id"]
        key = f"{self.api.name}:{qid}"
        name = get_quest_name(quest)
        needed = get_seconds_needed(quest)
        done = get_seconds_done(quest)

        state_update(key, status="RUNNING", done=done, needed=needed)
        log(self.api.name, f"Bắt đầu Video: {name}", "info")

        enrolled_at = get_enrolled_at(quest)
        enrolled_ts = (
            datetime.fromisoformat(enrolled_at.replace("Z", "+00:00")).timestamp()
            if enrolled_at else time.time()
        )

        while done < needed:
            timestamp = done + 7
            if (time.time() - enrolled_ts) + 10 - done >= 7:
                try:
                    r = self.api.post(f"/quests/{qid}/video-progress", {"timestamp": min(needed, timestamp + random.random())})
                except Exception as e:
                    log(self.api.name, f"Video error: {e}", "error")
                    time.sleep(3)
                    continue

                if r.status_code == 200:
                    if r.json().get("completed_at"):
                        state_update(key, done=needed)
                        break
                    done = min(needed, timestamp)
                    state_update(key, done=done)
                elif r.status_code == 429:
                    time.sleep(r.json().get("retry_after", 5) + 1)
                    continue
                elif r.status_code in (401, 403):
                    state_update(key, status="FAILED", note=f"HTTP {r.status_code}")
                    return
            if timestamp >= needed:
                break
            time.sleep(1)

        try:
            self.api.post(f"/quests/{qid}/video-progress", {"timestamp": needed})
        except Exception:
            pass

        state_update(key, status="DONE", done=needed, finished_at=time.time())
        log(self.api.name, f"Hoàn thành Video: {name}", "ok")
        self.done_ids.add(qid)

    def complete_heartbeat(self, quest: dict):
        qid = quest["id"]
        key = f"{self.api.name}:{qid}"
        name = get_quest_name(quest)
        task_type = get_task_type(quest) or "PLAY_ACTIVITY"
        needed = get_seconds_needed(quest)
        done = get_seconds_done(quest)

        state_update(key, status="RUNNING", done=done, needed=needed, task_type=task_type)
        log(self.api.name, f"Bắt đầu {task_type}: {name}", "info")

        stream_key = f"call:0:{random.randint(1000, 30000)}"
        while done < needed:
            try:
                r = self.api.post(f"/quests/{qid}/heartbeat", {"stream_key": stream_key, "terminal": False})
            except Exception as e:
                log(self.api.name, f"Heartbeat error: {e}", "error")
                time.sleep(HEARTBEAT_INTERVAL)
                continue

            if r.status_code == 200:
                body = r.json()
                val = body.get("progress", {}).get(task_type, {}).get("value", done)
                done = float(val.get("value", done) if isinstance(val, dict) else val) if val else done
                state_update(key, done=done)
                if body.get("completed_at") or done >= needed:
                    break
            elif r.status_code == 429:
                time.sleep(r.json().get("retry_after", 10) + 1)
                continue
            elif r.status_code in (401, 403):
                state_update(key, status="FAILED", note=f"HTTP {r.status_code}")
                return
            time.sleep(HEARTBEAT_INTERVAL)

        try:
            self.api.post(f"/quests/{qid}/heartbeat", {"stream_key": stream_key, "terminal": True})
        except Exception:
            pass

        state_update(key, status="DONE", done=needed, finished_at=time.time())
        log(self.api.name, f"Hoàn thành: {name}", "ok")
        self.done_ids.add(qid)

    def spawn_worker(self, quest: dict):
        qid = quest["id"]
        if qid in self.active_threads and self.active_threads[qid].is_alive():
            return

        task = get_task_type(quest)
        name = get_quest_name(quest)
        key = f"{self.api.name}:{qid}"

        # upsert state entry
        existing = STATE.get(key)
        if not existing:
            state_upsert(QuestEntry(
                key=key, token_name=self.api.name, quest_id=qid,
                name=name, task_type=task or "?",
                needed=get_seconds_needed(quest), done=get_seconds_done(quest),
                status="RUNNING",
            ))
        else:
            state_update(key, status="RUNNING", needed=get_seconds_needed(quest))

        target = self.complete_video if task in ("WATCH_VIDEO", "WATCH_VIDEO_ON_MOBILE") else self.complete_heartbeat

        def runner():
            try:
                target(quest)
            except Exception as e:
                log(self.api.name, f"Worker crash [{name}]: {e}", "error")
                state_update(key, status="FAILED", note=str(e)[:60])
            finally:
                self.active_threads.pop(qid, None)

        t = threading.Thread(target=runner, daemon=True, name=f"worker-{key}")
        self.active_threads[qid] = t
        t.start()

    def run(self):
        while True:
            try:
                quests = self.fetch_quests()

                # auto enroll
                if AUTO_ACCEPT:
                    for q in quests:
                        if not is_enrolled(q) and is_completable(q):
                            key = f"{self.api.name}:{q['id']}"
                            if key not in STATE:
                                state_upsert(QuestEntry(
                                    key=key, token_name=self.api.name, quest_id=q["id"],
                                    name=get_quest_name(q), task_type=get_task_type(q) or "?",
                                    needed=get_seconds_needed(q), done=0, status="ENROLLING",
                                ))
                            self.enroll_quest(q)

                # dispatch running quests
                for q in quests:
                    qid = q["id"]
                    if not is_enrolled(q) or is_completed(q):
                        continue
                    if qid in self.done_ids:
                        continue
                    if not is_completable(q):
                        continue
                    if is_unsupported(q):
                        continue
                    if qid in self.active_threads and self.active_threads[qid].is_alive():
                        continue
                    self.spawn_worker(q)

            except Exception as e:
                log(self.api.name, f"poll error: {e}", "error")

            time.sleep(POLL_INTERVAL)

def build_table() -> Panel:
    with STATE_LOCK:
        entries = sorted(STATE.values(), key=lambda e: (e.token_name, e.status == "DONE", e.name.lower()))
        log_snapshot = LOG_LINES[-8:]

    table = Table(expand=True, border_style="cyan", show_lines=False)
    table.add_column("Token", style="magenta", no_wrap=True)
    table.add_column("Quest", style="white", overflow="fold")
    table.add_column("Task", style="dim cyan", no_wrap=True)
    table.add_column("Progress", ratio=3)
    table.add_column("Time", style="yellow", no_wrap=True, justify="right")
    table.add_column("Status", no_wrap=True)

    for e in entries:
        if e.status == "DONE":
            status_txt = Text("DONE", style="bold green")
        elif e.status == "FAILED":
            status_txt = Text("FAILED", style="bold red")
        elif e.status == "RUNNING":
            status_txt = Text("RUNNING", style="bold cyan")
        elif e.status == "ENROLLING":
            status_txt = Text("ENROLL", style="yellow")
        else:
            status_txt = Text(e.status, style="dim")

        pct = e.pct
        bar_color = "green" if pct >= 100 else ("cyan" if pct >= 50 else "yellow")
        bar = ProgressBar(total=100, completed=pct, width=None, pulse=(e.status == "RUNNING" and pct < 100))

        progress_render = Table.grid(expand=True)
        progress_render.add_column(ratio=1)
        progress_render.add_column(justify="right", width=8)
        progress_render.add_row(bar, Text(f"{pct:5.1f}%", style=bar_color))

        time_txt = f"{int(e.done)}/{int(e.needed)}s"
        table.add_row(e.token_name, e.name, e.task_type, progress_render, time_txt, status_txt)

    if not entries:
        table.add_row("—", "Waiting for quests...", "—", Text(""), "—", Text(""))

    log_panel = Text()
    for ts, lvl, prefix, msg in log_snapshot:
        c = {"ok": "green", "error": "red", "info": "cyan"}.get(lvl, "yellow")
        log_panel.append(f"[{prefix}] ", style="magenta")
        log_panel.append(msg + "\n", style=c)

    header = Align.center(Text("ORB DISCORD FARMER — PARALLEL", style="bold cyan"))
    layout = Table.grid(expand=True)
    layout.add_row(header)
    layout.add_row(table)
    layout.add_row(Panel(log_panel, title="log", border_style="dim", padding=(0, 1)))

    return Panel(layout, border_style="cyan", padding=(0, 1))
def main():
    os.system("cls" if os.name == "nt" else "clear")
    console.print(Align.center(Text("CÀY ORB DISCORD — PARALLEL", style="bold cyan")))
    console.print(Align.center(Text("Cày song song nhiều token + nhiều quest, hiển thị % realtime", style="italic yellow")))
    console.print()

    tokens_input = Prompt.ask("[bold magenta]Nhập danh sách Token (cách nhau dấu phẩy)[/]")
    tokens = [t.strip() for t in tokens_input.split(",") if t.strip()]
    if not tokens:
        return

    console.print(f"[green]Đã nhận {len(tokens)} tokens. Đang lấy build number...[/]")
    bn = fetch_latest_build_number()

    valid_apis = []
    for tk in tokens:
        api = DiscordAPI(tk, bn)
        if api.validate_token():
            valid_apis.append(api)

    if not valid_apis:
        console.print("[red]Không có token hợp lệ.[/]")
        return

    for api in valid_apis:
        completer = QuestAutocompleter(api)
        threading.Thread(target=completer.run, daemon=True, name=f"poll-{api.name}").start()

    with Live(build_table(), console=console, refresh_per_second=2, screen=True) as live:
        try:
            while True:
                live.update(build_table())
                time.sleep(0.5)
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        pass