import os
import sys
import json
import getpass
import requests
from datetime import datetime, timezone

try:
    from rich.console import Console
    from rich.prompt import Prompt
    from rich.panel import Panel
    from rich.table import Table
    from rich import box
except ImportError:
    print("pip install rich requests"); sys.exit(1)

console = Console()

API = "https://discord.com/api/v10"
HEADERS_BASE = {
    "Accept": "application/json",
    "Accept-Language": "en-US,en;q=0.9",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
}

MENU_ART = r"""

⠤⣤⣤⣤⣄⣀⣀⣀⣀⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⣀⣠⣤⠤⠤⠴⠶⠶⠶⠶
⢠⣤⣤⡄⣤⣤⣤⠄⣀⠉⣉⣙⠒⠤⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⠴⠘⣉⢡⣤⡤⠐⣶⡆⢶⠀⣶⣶⡦
⣄⢻⣿⣧⠻⠇⠋⠀⠋⠀⢘⣿⢳⣦⣌⠳⠄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠞⣡⣴⣧⠻⣄⢸⣿⣿⡟⢁⡻⣸⣿⡿⠁
⠈⠃⠙⢿⣧⣙⠶⣿⣿⡷⢘⣡⣿⣿⣿⣷⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⣾⣿⣿⣿⣷⣝⡳⠶⠶⠾⣛⣵⡿⠋⠀⠀
⠀⠀⠀⠀⠉⠻⣿⣶⠂⠘⠛⠛⠛⢛⡛⠋⠉⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠉⠉⠛⠀⠉⠒⠛⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⣿⡇⠀⠀⠀⠀⠀⢸⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⣿⡇⠀⠀⠀⠀⠀⣾⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⣿⡇⠀⠀⠀⠀⠀⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⢻⡁⠀⠀⠀⠀⠀⢸⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠘⡇⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀ ⠀⠀⠀⠿

"""
def hidden_input(prompt_text: str = "Nhập token") -> str:
    """
    Nhập token mà hiển thị dấu * thay vì ký tự thật.
    - Windows: dùng msvcrt
    - Linux/macOS: dùng termios/tty
    """
    if os.name == "nt":
        import msvcrt
        console.print(f"[bold magenta]{prompt_text}[/]", end=" ")
        chars = []
        while True:
            ch = msvcrt.getwch()
            if ch in ("\r", "\n"):
                print()
                break
            if ch == "\x08":  # Backspace
                if chars:
                    chars.pop()
                    sys.stdout.write("\b \b")
                    sys.stdout.flush()
                continue
            if ch == "\x03":  # Ctrl+C
                print()
                raise KeyboardInterrupt
            chars.append(ch)
            sys.stdout.write("*")
            sys.stdout.flush()
        return "".join(chars).strip()
    else:
        import termios, tty
        console.print(f"[bold magenta]{prompt_text}[/]", end=" ")
        fd = sys.stdin.fileno()
        old = termios.tcgetattr(fd)
        try:
            tty.setraw(fd)
            chars = []
            while True:
                ch = sys.stdin.read(1)
                if ch in ("\r", "\n"):
                    sys.stdout.write("\n")
                    sys.stdout.flush()
                    break
                if ch in ("\x7f", "\x08"):  # Backspace
                    if chars:
                        chars.pop()
                        sys.stdout.write("\b \b")
                        sys.stdout.flush()
                    continue
                if ch == "\x03":
                    sys.stdout.write("\n")
                    sys.stdout.flush()
                    raise KeyboardInterrupt
                chars.append(ch)
                sys.stdout.write("*")
                sys.stdout.flush()
            return "".join(chars).strip()
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old)
DISCORD_EPOCH = 1420070400000

def snowflake_to_dt(snowflake: str) -> str:
    try:
        ms = (int(snowflake) >> 22) + DISCORD_EPOCH
        dt = datetime.fromtimestamp(ms / 1000, tz=timezone.utc)
        return dt.strftime("%Y-%m-%d %H:%M:%S UTC")
    except Exception:
        return "?"
def check_token(token: str) -> dict:
    token = token.strip()
    if not token or len(token) < 20:
        return {"alive": False, "user": None, "error": "Token quá ngắn / rỗng"}

    headers = {**HEADERS_BASE, "Authorization": token}
    try:
        r = requests.get(f"{API}/users/@me", headers=headers, timeout=15)
    except requests.RequestException as e:
        return {"alive": False, "user": None, "error": f"Network: {e}"}

    if r.status_code == 200:
        try:
            return {"alive": True, "user": r.json(), "error": None}
        except Exception:
            return {"alive": False, "user": None, "error": "JSON parse fail"}

    if r.status_code == 401:
        headers_bot = {**HEADERS_BASE, "Authorization": f"Bot {token}"}
        try:
            r2 = requests.get(f"{API}/users/@me", headers=headers_bot, timeout=15)
            if r2.status_code == 200:
                return {"alive": True, "user": r2.json(), "error": "BOT TOKEN"}
        except Exception:
            pass
        return {"alive": False, "user": None, "error": "401 Unauthorized (token chết hoặc sai)"}

    if r.status_code == 403:
        return {"alive": False, "user": None, "error": "403 Forbidden (bị lock?)"}

    if r.status_code == 429:
        try:
            retry = r.json().get("retry_after", "?")
        except Exception:
            retry = "?"
        return {"alive": False, "user": None, "error": f"429 Rate limited (retry {retry}s)"}

    return {"alive": False, "user": None, "error": f"HTTP {r.status_code}: {r.text[:100]}"}

def api_get(token: str, path: str, params=None):
    headers = {**HEADERS_BASE, "Authorization": token}
    try:
        r = requests.get(f"{API}{path}", headers=headers, params=params, timeout=15)
        if r.status_code == 200:
            return r.json()
        return None
    except Exception:
        return None
def gather_info(token: str, user: dict) -> dict:
    info = {
        "id": user.get("id", "?"),
        "username": user.get("username", "?"),
        "global_name": user.get("global_name") or user.get("username", "?"),
        "discriminator": user.get("discriminator", "0"),
        "email": user.get("email"),
        "verified": user.get("verified"),
        "phone": user.get("phone"),
        "mfa": user.get("mfa_enabled"),
        "locale": user.get("locale"),
        "premium_type": user.get("premium_type", 0),
        "created_at": snowflake_to_dt(user.get("id", "0")),
        "guilds": [], "owned_guilds": [], "friends": [],
        "blocked": [], "pending_in": [], "pending_out": [],
        "connections": [], "billing": [], "subscriptions": [],
        "orbs": None, "nitro": None,
    }

    pt = info["premium_type"]
    info["nitro"] = {0: "Không có", 1: "Nitro Classic", 2: "Nitro", 3: "Nitro Basic"}.get(pt, f"Type {pt}")

    guilds = api_get(token, "/users/@me/guilds")
    if isinstance(guilds, list):
        info["guilds"] = guilds
        info["owned_guilds"] = [g for g in guilds if g.get("owner")]

    rel = api_get(token, "/users/@me/relationships")
    if isinstance(rel, list):
        for r in rel:
            t = r.get("type")
            other = r.get("user", {})
            entry = {"id": other.get("id"), "username": other.get("username"),
                     "global_name": other.get("global_name")}
            if t == 1: info["friends"].append(entry)
            elif t == 2: info["blocked"].append(entry)
            elif t == 3: info["pending_in"].append(entry)
            elif t == 4: info["pending_out"].append(entry)

    conns = api_get(token, "/users/@me/connections")
    if isinstance(conns, list):
        info["connections"] = [
            {"type": c.get("type"), "name": c.get("name"),
             "verified": c.get("verified"), "id": c.get("id")}
            for c in conns
        ]

    billing = api_get(token, "/users/@me/billing/payment-sources")
    if isinstance(billing, list):
        for b in billing:
            info["billing"].append({
                "type": b.get("type"), "brand": b.get("brand"),
                "last_4": b.get("last_4"), "invalid": b.get("invalid", False),
            })

    subs = api_get(token, "/users/@me/billing/subscriptions")
    if isinstance(subs, list):
        info["subscriptions"] = subs

    for orb_path in ("/users/@me/billing/orbs", "/users/@me/orbs",
                     "/users/@me/billing/wallet", "/users/@me/wallet"):
        orb = api_get(token, orb_path)
        if orb is not None:
            if isinstance(orb, dict):
                info["orbs"] = orb.get("balance") or orb.get("orbs") or orb
            else:
                info["orbs"] = orb
            break

    return info
def display_result(token: str, result: dict, info: dict = None):
    if not result["alive"]:
        console.print(Panel(
            f"[bold red]✘ TOKEN CHẾT[/]\n"
            f"[red]Lý do:[/] {result['error']}\n"
            f"[dim]Token: {token[:6]}...{token[-4:] if len(token)>10 else ''}[/]",
            border_style="red", title="Kết quả"
        ))
        return

    u = result["user"]
    if info is None:
        info = gather_info(token, u)

    console.print(Panel(
        f"[bold green]✔ TOKEN SỐNG[/]"
        + (f" [yellow]({result['error']})[/]" if result['error'] else ""),
        border_style="green"
    ))

    basic = Table(box=box.SIMPLE, show_header=False, border_style="cyan")
    basic.add_column("Field", style="bright_cyan", width=20)
    basic.add_column("Value", style="white")
    basic.add_row("ID", info["id"])
    basic.add_row("Username", info["username"])
    basic.add_row("Display name", info["global_name"])
    basic.add_row("Email", str(info["email"]))
    basic.add_row("Phone", str(info["phone"]))
    basic.add_row("Verified", "✅" if info["verified"] else "❌")
    basic.add_row("MFA", "✅" if info["mfa"] else "❌")
    basic.add_row("Locale", str(info["locale"]))
    basic.add_row("Ngày tạo acc", info["created_at"])
    basic.add_row("Nitro", info["nitro"])
    basic.add_row("Orbs", str(info["orbs"]) if info["orbs"] is not None else "❓ (endpoint không public)")
    console.print(Panel(basic, title="[bold]👤 Thông tin tài khoản[/]", border_style="blue"))

    if info["guilds"]:
        g_tbl = Table(box=box.SIMPLE, border_style="magenta")
        g_tbl.add_column("#", justify="right", width=4)
        g_tbl.add_column("Tên server", style="white")
        g_tbl.add_column("ID", style="dim")
        g_tbl.add_column("Owner", justify="center")
        for i, g in enumerate(info["guilds"][:50], 1):
            g_tbl.add_row(str(i), g.get("name", "?"), str(g.get("id")), "👑" if g.get("owner") else "")
        if len(info["guilds"]) > 50:
            g_tbl.add_row("...", f"+{len(info['guilds'])-50} server khác", "", "")
        console.print(Panel(g_tbl, title=f"[bold]🏰 Guilds ({len(info['guilds'])})[/]", border_style="magenta"))
    else:
        console.print(Panel("[dim]Không có guild nào[/]", title="[bold]🏰 Guilds (0)[/]", border_style="magenta"))

    if info["owned_guilds"]:
        o_tbl = Table(box=box.SIMPLE, border_style="yellow")
        o_tbl.add_column("#", justify="right", width=4)
        o_tbl.add_column("Tên server sở hữu", style="bright_yellow")
        o_tbl.add_column("ID", style="dim")
        for i, g in enumerate(info["owned_guilds"][:30], 1):
            o_tbl.add_row(str(i), g.get("name", "?"), str(g.get("id")))
        console.print(Panel(o_tbl, title=f"[bold]👑 Owned guilds ({len(info['owned_guilds'])})[/]", border_style="yellow"))

    f_tbl = Table(box=box.SIMPLE, border_style="green")
    f_tbl.add_column("#", justify="right", width=4)
    f_tbl.add_column("Bạn bè", style="bright_green")
    f_tbl.add_column("ID", style="dim")
    for i, f in enumerate(info["friends"][:50], 1):
        f_tbl.add_row(str(i), f.get("global_name") or f.get("username", "?"), str(f.get("id")))
    if len(info["friends"]) > 50:
        f_tbl.add_row("...", f"+{len(info['friends'])-50} người khác", "")
    console.print(Panel(
        f_tbl,
        title=f"[bold]👥 Bạn bè ({len(info['friends'])}) · "
              f"Blocked ({len(info['blocked'])}) · "
              f"Chờ ({len(info['pending_in'])} in / {len(info['pending_out'])} out)[/]",
        border_style="green"
    ))

    if info["connections"]:
        c_tbl = Table(box=box.SIMPLE, border_style="cyan")
        c_tbl.add_column("#", justify="right", width=4)
        c_tbl.add_column("Nền tảng", style="cyan")
        c_tbl.add_column("Tên", style="white")
        c_tbl.add_column("Verified", justify="center")
        for i, c in enumerate(info["connections"], 1):
            c_tbl.add_row(str(i), str(c["type"]), str(c["name"]), "✅" if c["verified"] else "❌")
        console.print(Panel(c_tbl, title=f"[bold]🔗 Connections ({len(info['connections'])})[/]", border_style="cyan"))

    if info["billing"]:
        b_tbl = Table(box=box.SIMPLE, border_style="yellow")
        b_tbl.add_column("#", justify="right", width=4)
        b_tbl.add_column("Loại", style="yellow")
        b_tbl.add_column("Brand", style="white")
        b_tbl.add_column("Last 4", style="dim")
        b_tbl.add_column("Invalid", justify="center")
        for i, b in enumerate(info["billing"], 1):
            b_tbl.add_row(str(i), str(b["type"]), str(b["brand"]), str(b["last_4"]),
                          "❌" if b["invalid"] else "✅")
        console.print(Panel(b_tbl, title=f"[bold]💳 Billing ({len(info['billing'])})[/]", border_style="yellow"))
    else:
        console.print(Panel("[dim]Không có payment source[/]", title="[bold]💳 Billing (0)[/]", border_style="yellow"))

    if info["subscriptions"]:
        s_tbl = Table(box=box.SIMPLE, border_style="bright_blue")
        s_tbl.add_column("#", justify="right", width=4)
        s_tbl.add_column("ID", style="dim")
        s_tbl.add_column("Status", style="white")
        s_tbl.add_column("Period End", style="dim")
        status_map = {0: "Active", 1: "Inactive", 2: "Ending"}
        for i, s in enumerate(info["subscriptions"][:10], 1):
            s_tbl.add_row(str(i), str(s.get("id", "?")),
                          status_map.get(s.get("status"), str(s.get("status"))),
                          str(s.get("current_period_end", "?"))[:10])
        console.print(Panel(s_tbl, title=f"[bold]📦 Subscriptions ({len(info['subscriptions'])})[/]", border_style="bright_blue"))
def header():
    os.system("cls" if os.name == "nt" else "clear")
    console.print(MENU_ART, style="bright_cyan", highlight=False)
    console.print(Panel.fit(
        "[bold cyan]🔍 DISCORD TOKEN CHECKER 🔍[/]\n"
        "[dim]TOOL BY DEV HAPHONG[/]",
        border_style="bright_blue"
    ))
    console.print()

def show_menu():
    console.print("[bold yellow]📌 MENU:[/]")
    console.print("  [bold green][1][/] Nhập 1 token để check")
    console.print("  [bold red][2][/] Check nhiều token (mỗi dòng 1 token)")
    console.print("  [bold blue][0][/] Thoát")
    console.print()
def run_single(token: str):
    console.print(f"\n[dim]→ Đang check token...[/]")
    result = check_token(token)
    if not result["alive"]:
        display_result(token, result)
    else:
        info = gather_info(token, result["user"])
        display_result(token, result, info)

def run_bulk():
    console.print("[bold yellow]📝 Nhập token (mỗi dòng 1 token). Dòng trống để kết thúc:[/]")
    tokens = []
    while True:
        line = hidden_input("Token")
        if not line:
            break
        tokens.append(line)
    if not tokens:
        console.print("[red]Không có token nào.[/]")
        return
    for i, tk in enumerate(tokens, 1):
        console.print(f"\n[bold cyan][{i}/{len(tokens)}][/]")
        run_single(tk)

def main():
    while True:
        header()
        show_menu()
        choice = Prompt.ask("[bold magenta]👉 Chọn[/]", choices=["0", "1", "2"])

        if choice == "0":
            console.print("[bold red]Tạm biệt.[/]")
            break
        elif choice == "1":
            token = hidden_input("Nhập token")
            if token:
                run_single(token)
        elif choice == "2":
            run_bulk()

        console.print()
        input("[dim]Enter để về menu...[/]")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        console.print("\n[bold red]Đã dừng.[/]")