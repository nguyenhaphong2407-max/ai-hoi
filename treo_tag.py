import requests, re, ssl, certifi, json, os, time, datetime, httpx
from rich.console import Console
from rich.prompt import Prompt
from rich.panel import Panel
from rich.align import Align
from rich.text import Text
from rich.table import Table
console = Console()
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
def read_file_robust(file_path):
    try:
        with open(file_path, 'rb') as f: raw = f.read()
        if raw.startswith(b'\xff\xfe') or raw.startswith(b'\xfe\xff'): return raw.decode('utf-16').lstrip('\ufeff')
        if raw.startswith(b'\xef\xbb\xbf'): return raw.decode('utf-8-sig')
        try: return raw.decode('utf-8')
        except:
            try: return raw.decode('cp1258')
            except: return raw.decode('latin-1')
    except: return None
def get_uid_fbdtsg(ck):
    try:
        headers = {'Accept': 'text/html', 'Cookie': ck, 'User-Agent': 'Mozilla/5.0'}
        r = requests.get('https://www.facebook.com/', headers=headers, timeout=15)
        if r.status_code != 200: return None, None, None, None, None, None
        html = r.text; uid=None; fb=None; jz=None
        for s in re.findall(r'<script id="__eqmc" type="application/json[^>]*>(.*?)</script>', html):
            try:
                d = json.loads(s)
                if 'u' in d:
                    m = re.search(r'__user=(\d+)', d['u'])
                    if m: uid = m.group(1); break
            except: pass
        m = re.search(r'"f":"([^"]+)"', html)
        if m: fb = m.group(1)
        m = re.search(r'jazoest=(\d+)', html)
        if m: jz = m.group(1)
        m = re.search(r'"server_revision":(\d+)', html); rev = m.group(1) if m else ""
        m = re.search(r'__a=(\d+)', html); a = m.group(1) if m else "1"
        return uid, fb, rev, "1b", a, jz
    except: return None, None, None, None, None, None
def send_messages(user_id, fb_dtsg, rev, req, a, ck, idbox, lines, delay, tag_name, tag_uid):
    ssl_context = ssl.create_default_context(cafile=certifi.where())
    transport = httpx.HTTPTransport(verify=ssl_context, retries=5)
    cj = httpx.Cookies()
    for p in ck.split(';'):
        if '=' in p: k, v = p.strip().split('=', 1); cj.set(k, v, domain='facebook.com')
    table = Table(show_header=True, header_style="bold magenta", expand=True)
    table.add_column("Thời Gian", style="dim", width=10); table.add_column("Trạng Thái", style="bold", width=15); table.add_column("Nội Dung", style="cyan")
    tag_str = f"@{tag_name}"
    with httpx.Client(transport=transport, cookies=cj, timeout=30.0) as client:
        client.headers.update({'Accept': '*/*', 'Content-Type': 'application/x-www-form-urlencoded', 'User-Agent': "python-http/ Jogos 27.0"})
        idx=0
        while True:
            ts = int(datetime.datetime.now().timestamp() * 1000)
            text = lines[idx % len(lines)]
            body = f"{text} {tag_str}"
            offset = len(text) + 1; length = len(tag_str)
            payload = {'action_type': 'ma-type:user-generated-message', 'body': body, 'client': 'mercury', 'author': f'fbid:{user_id}', 'timestamp': str(ts), 'timestamp_absolute': 'Today', 'timestamp_relative': datetime.datetime.now().strftime('%H:%M'), 'source': 'source:chat:web', 'status': '0', 'offline_threading_id': str(ts), 'message_id': str(ts), '__user': user_id, '__a': a, '__req': req, '__rev': rev, 'fb_dtsg': fb_dtsg, 'thread_fbid': idbox, 'profile_mentions[0][offset]': offset, 'profile_mentions[0][length]': length, 'profile_mentions[0][id]': tag_uid}
            now_str = datetime.datetime.now().strftime('%H:%M:%S')
            try:
                res = client.post('https://www.facebook.com/messaging/send/', data=payload)
                if res.status_code == 200: table.add_row(now_str, "[green]OK[/]", body[:40] + "...")
                else: table.add_row(now_str, f"[red]Lỗi {res.status_code}[/]", "")
                if len(table.rows) > 10: table.rows.pop(0)
                console.print(table); time.sleep(delay); idx += 1
            except Exception as e:
                table.add_row(now_str, "[bold red]Mạng lỗi[/]", str(e)[:40])
                if len(table.rows) > 10: table.rows.pop(0)
                console.print(table); time.sleep(2)
def main():
    os.system('cls' if os.name == 'nt' else 'clear')
    ck = Prompt.ask("[bold magenta]Nhập Cookie Facebook[/]")
    idbox = Prompt.ask("[bold magenta]Nhập ID Box[/]")
    file_path = Prompt.ask("[bold magenta]Nhập đường dẫn file txt[/]")
    tag_name = Prompt.ask("[bold magenta]Nhập TÊN hiển thị của người cần tag[/]")
    tag_uid = Prompt.ask("[bold magenta]Nhập UID người cần tag[/]")
    if not os.path.isabs(file_path): file_path = os.path.join(BASE_DIR, file_path)
    if not os.path.exists(file_path): return
    content = read_file_robust(file_path)
    if not content: return
    lines = [line.strip() for line in content.splitlines() if line.strip()]
    delay = float(Prompt.ask("[bold magenta]Delay (giây)[/]", default="1.5"))
    user_id, fb_dtsg, rev, req, a, jazoest = get_uid_fbdtsg(ck)
    if user_id and fb_dtsg: send_messages(user_id, fb_dtsg, rev, req, a, ck, idbox, lines, delay, tag_name, tag_uid)
if __name__ == "__main__":
    try: main()
    except KeyboardInterrupt: pass