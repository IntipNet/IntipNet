import os
import questionary
from core import banner
from core import system
from core import log

def main():
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        banner.banner()
        log.logger.info("User started the application.")
        action = questionary.select(
            "What would you like to do?",
            choices=[
                "Nmap",
                "Dirsearch",
                "Subfinder",
                "Exit"
            ]
        ).ask()

        if action == "Nmap":
            target = questionary.text("Enter the target IP or domain:").ask()
            from module import nmap
            nmap.nmap(target)

        elif action == "Dirsearch":
            target = questionary.text("Enter the target URL:").ask()
            from module import dirsearch
            dirsearch.dirsearch(target)

        elif action == "Subfinder":
            target = questionary.text("Enter the target domain:").ask()
            from module import subfinder
            subfinder.subfinder(target)

        elif action == "Exit":
            print("Goodbye!")
            break

if __name__ == "__main__":
    main()