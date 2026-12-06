from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich.prompt import Prompt
import time
import random
import os

console = Console()

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def banner():
    console.print(Panel.fit(
        "[bold green]BLACKSEC PRO TERMINAL v2.0 BY MR FAL[/bold green]\n"
        "Type 'help' to begin",
        border_style="green"
    ))

def fake_nmap():
    console.print("\n[green]Starting Nmap 7.93 ( https://nmap.org )[/green]")
    time.sleep(1)
    ip = f"192.168.1.{random.randint(1,254)}"
    console.print(f"[green]Nmap scan report for {ip}[/green]")
    console.print("Host is up (0.032s latency).")
    console.print("\nPORT     STATE SERVICE")
    ports = [
        "22/tcp   open  ssh",
        "80/tcp   open  http",
        "443/tcp  open  https",
        "3306/tcp closed mysql"
    ]
    for port in ports:
        console.print(port)
        time.sleep(0.3)
    console.print("\n[bold green]Nmap done.[/bold green]\n")

def fake_msf():
    console.print("\n[bold green]Metasploit Framework Console[/bold green]")
    time.sleep(1)
    console.print("msf6 > use exploit/windows/smb/ms17_010")
    time.sleep(1)
    console.print("msf6 exploit(ms17_010) > set RHOSTS 192.168.1.10")
    time.sleep(1)
    console.print("msf6 exploit(ms17_010) > exploit\n")
    time.sleep(1)
    console.print("[green][*] Started reverse TCP handler[/green]")
    time.sleep(1)
    console.print("[green][*] Session opened[/green]\n")

def matrix():
    console.print("\n[green]Matrix stream starting...[/green]")
    for _ in range(20):
        line = "".join(random.choice("01") for _ in range(60))
        console.print(line)
        time.sleep(0.05)
    console.print("[green]Matrix stopped.[/green]\n")

def main():
    clear()
    banner()

    while True:
        cmd = Prompt.ask("[bold green]blacksec@root:~$[/bold green]")

        if cmd == "help":
            console.print("""
[green]Available Commands:
help
clear
whoami
status
nmap
msfconsole
matrix
exit
[/green]
""")

        elif cmd == "clear":
            clear()
            banner()

        elif cmd == "whoami":
            console.print("[green]User: security_admin[/green]")
            console.print("[green]Access Level: ROOT[/green]\n")

        elif cmd == "status":
            console.print("""
[green]System: SECURE
Firewall: ACTIVE
IDS: RUNNING
Encryption: AES-256 ENABLED
[/green]
""")

        elif cmd == "nmap":
            fake_nmap()

        elif cmd == "msfconsole":
            fake_msf()

        elif cmd == "matrix":
            matrix()

        elif cmd == "exit":
            console.print("[red]Exiting BlackSec...[/red]")
            break

        else:
            console.print("[red]Command not found[/red]\n")

if __name__ == "__main__":
    main()