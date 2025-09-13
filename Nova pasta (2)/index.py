import webbrowser
import subprocess
import time
import sys
import os

def abrir_links(links, delay=0.5):
    for link in links:
        try:
            webbrowser.open_new_tab(link)
            time.sleep(delay)
        except Exception as e:
            print(f"Erro ao abrir {link}: {e}")

def abrir_apps(apps, delay_between=0.5):
    for app in apps:
        try:
            # garante string bruta e caminho absoluto
            path = os.path.abspath(app)
            subprocess.Popen(path)
            time.sleep(delay_between)
        except FileNotFoundError:
            print(f"Arquivo não encontrado: {app}")
        except Exception as e:
            print(f"Erro ao abrir {app}: {e}")

def main():
    links = [
        "https://focoensino.github.io/Hub-da-escola/",
    ]
    apps = [
        r"C:\Users\aluno foco\AppData\Local\Programs\Microsoft VS Code\Code.exe",
    ]
    abrir_links(links)
    abrir_apps(apps)

if __name__ == "__main__":
    main()
