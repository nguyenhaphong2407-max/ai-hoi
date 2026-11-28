import aiohttp
import asyncio
import os
import sys
import json
import time
import random
import base64

R="\033[0m"
B="\033[1m"
rd="\033[38;5;196m"
rdk="\033[38;5;88m"
rdp="\033[38;5;52m"
bk="\033[38;5;236m"
gy="\033[38;5;240m"
wh="\033[38;5;252m"
yl="\033[38;5;226m"
gr="\033[38;5;46m"

G=[196,160,124,88,52,236]

def gt(t,s=0):
    o=""
    for i,c in enumerate(t):
        o+=f"\033[38;5;{G[(s+i)%len(G)]}m{c}"
    return o+R

def gl(w,c="─"):
    o=""
    for i in range(w):
        o+=f"\033[38;5;{G[int(i/max(1,w-1)*(len(G)-1))]}m{c}"
    return o+R

def cl():
    os.system('cls' if os.name=='nt' else 'clear')

def bn():
    cl()
    art=[
        r"   __  ___   __   _  __ ___    __  __",
        r"  / / / _ | / /  / |/ // _ |  / / / / ",
        r" / / / __ |/ /__/    // __ | / /_/ / ",
        r"/_/ /_/ |_/____/_/|_//_/ |_|/___/_/   ",
        r"   D E V   H A   P H O G    X     H O A I    A N ",
    ]
    print()
    for i,l in enumerate(art):
        print(f"  \033[38;5;{G[i%len(G)]}m{l}{R}")
    print(f"  {gl(56)}")
    print(f"  {rdp}╭{gl(54)}╮{R}")
    print(f"  {rdp}│{R}  {rd}{B}TOOL HYPESQUAD{R}  {bk}•{R}  {wh}HPG STORE{R}")
    print(f"  {rdp}╰{gl(54)}╯{R}")
    print(f"  {gl(56)}\n")

API="https://discord.com/api/v9"

def get_headers(token):
    ua = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    sp = {
        "os": "Windows", "browser": "Chrome", "device": "",
        "system_locale": "en-US", "browser_user_agent": ua,
        "browser_version": "120.0.0.0", "os_version": "10",
        "release_channel": "stable", "client_build_number": random.randint(320000, 340000),
        "client_event_source": None
    }
    sp_b64 = base64.b64encode(json.dumps(sp, separators=(',', ':')).encode()).decode()

    return {
        "Authorization": token.strip(),
        "Content-Type": "application/json",
        "User-Agent": ua,
        "X-Super-Properties": sp_b64,
        "X-Discord-Locale": "en-US",
        "X-Debug-Options": "bugReporterEnabled",
        "Origin": "https://discord.com",
        "Referer": "https://discord.com/channels/@me",
        "Sec-Fetch-Dest": "empty",
        "Sec-Fetch-Mode": "cors",
        "Sec-Fetch-Site": "same-origin",
        "Accept": "*/*",
    }

async def check_token(session, token):
    try:
        async with session.get(f"{API}/users/@me", headers=get_headers(token), timeout=10) as resp:
            if resp.status == 200:
                data = await resp.json()
                return True, data.get("username", "Unknown")
            return False, f"Status {resp.status}"
    except Exception as e:
        return False, str(e)

async def thao_tac_badge(session, token, house_id):
    if house_id == 0:
        url = f"{API}/hypesquad/online"
        await asyncio.sleep(random.uniform(0.5, 2.0))
        try:
            async with session.delete(url, headers=get_headers(token), timeout=10) as resp:
                if resp.status in [200, 204]:
                    return True, "Đã gỡ badge"
                else:
                    text = await resp.text()
                    return False, f"Status {resp.status}: {text[:100]}"
        except Exception as e:
            return False, str(e)
    else:
        url = f"{API}/hypesquad/online"
        payload = {"house_id": house_id}
        await asyncio.sleep(random.uniform(0.5, 2.0))
        try:
            async with session.post(url, headers=get_headers(token), json=payload, timeout=10) as resp:
                if resp.status in [200, 204]:
                    return True, "OK"
                else:
                    text = await resp.text()
                    return False, f"Status {resp.status}: {text[:100]}"
        except Exception as e:
            return False, str(e)

async def xu_ly_file(file_path, house_id, hanh_dong):
    if not os.path.exists(file_path):
        print(f"  {rdp}[!] File không tồn tại: {file_path}{R}")
        return

    with open(file_path, "r", encoding="utf-8") as f:
        tokens = [line.strip() for line in f if line.strip()]

    if not tokens:
        print(f"  {rdp}[!] File token rỗng!{R}")
        return

    print(f"\n  {gy}Đang {hanh_dong} {len(tokens)} token...{R}\n")
    
    thanh_cong = 0
    that_bai = 0

    async with aiohttp.ClientSession() as session:
        for i, token in enumerate(tokens, 1):
            short_tk = token[:15] + "..."
            print(f"  {bk}[{i}/{len(tokens)}]{R} {wh}Đang check {short_tk}{R}", end="\r")
            
            alive, info = await check_token(session, token)
            
            if not alive:
                print(f"  {rd}[✕]{R} {gy}Token {short_tk} die ({info}). Bỏ qua.{R}          ")
                that_bai += 1
                await asyncio.sleep(random.uniform(2.0, 4.0))
                continue

            ok, msg = await thao_tac_badge(session, token, house_id)
            
            if ok:
                print(f"  {gr}[✓]{R} {gy}Token {short_tk} ({info}) -> {gr}{msg}!{R}          ")
                thanh_cong += 1
            else:
                print(f"  {rd}[✕]{R} {gy}Token {short_tk} ({info}) -> Thất bại: {msg}{R}          ")
                that_bai += 1

            if i < len(tokens):
                delay = random.uniform(3.0, 6.0)
                print(f"  {bk}... Nghỉ {delay:.1f}s trước khi sang acc tiếp theo{R}", end="\r")
                await asyncio.sleep(delay)

    print(f"\n  {rdp}╭{'─'*50}╮{R}")
    print(f"  {rdp}│{R}  {wh}KẾT QUẢ:{R}")
    print(f"  {rdp}│{R}  {gr}Thành công: {thanh_cong}{R}")
    print(f"  {rdp}│{R}  {rd}Thất bại  : {that_bai}{R}")
    print(f"  {rdp}╰{'─'*50}╯{R}")
    print(f"\n  {yl}[!] Mở Discord nhấn Ctrl+R để refresh.{R}")

async def main():
    bn()
    
    print(f"  {rd}{B}[1]{R} {wh}Gắn Badge{R}")
    print(f"  {rd}{B}[2]{R} {wh}Gỡ Badge{R}")
    print(f"  {rd}{B}[0]{R} {wh}Thoát{R}\n")
    
    lua_chon = input(f"  {rd}▸{R} {wh}Chọn chức năng:{R} ").strip()
    
    if lua_chon == "0":
        print(f"  {gy}Tạm biệt!{R}")
        return
        
    if lua_chon == "1":
        house = input(f"\n  {rd}▸{R} {wh}Chọn house (1=Tím, 2=Cam, 3=Xanh):{R} ").strip()
        if house not in ["1", "2", "3"]:
            print(f"  {rdp}[!] Sai cú pháp!{R}")
            return
        hid = int(house)
        hd = "gắn badge"
    elif lua_chon == "2":
        hid = 0
        hd = "gỡ badge"
    else:
        print(f"  {rdp}[!] Lựa chọn không hợp lệ!{R}")
        return
        
    file_token = input(f"\n  {rd}▸{R} {wh}Nhập file chứa token:{R} ").strip()
    if not file_token:
        print(f"  {rdp}[!] Chưa nhập file!{R}")
        return
    
    await xu_ly_file(file_token, hid, hd)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print(f"\n  {bk}Đã dừng tool.{R}")
