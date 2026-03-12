import questionary
from core import system
from core import log

def nmap(target):
    log.logger.info(f"Starting nmap scan on {target}")
    print(f"Running nmap on {target}...")

    actions = questionary.checkbox(
        "Select nmap scan types:",
        choices=[
            "Quick Scan (-T4)",
            "Intense Scan (-T4 -A)",
            "UDP Scan (-sU)",
            "Version Detection (-sV)"
        ]
    ).ask()

    try:
        for action in actions:
            if action == "Quick Scan (-T4)":
                log.logger.info(f"Running quick scan on {target}")
                output = system.runcmd(["nmap", "-T4", target])
                log.logger.info(f"Quick Scan results for {target}:\n{output}")
                print(f"Quick Scan results for {target}:\n{output}")

                save = questionary.confirm("Do you want to save the results?").ask()

                if save:
                    filename = questionary.text("Enter the filename to save the results:").ask()
                    save = questionary.confirm("Are you sure you want to save the results?").ask()

                    if not save:
                        new = questionary.confirm("Do you want to choose a different filename?").ask()
                        if new:
                            filename = questionary.text("Enter the new filename to save the results:").ask()
                            with open(filename, "w") as f:
                                f.write(output)
                        else:
                            print("Results not saved.")
                            log.logger.info("Results not saved.")
                        continue

                    with open(filename, "w") as f:
                        f.write(output)
                    print(f"Results saved to {filename}")
                    log.logger.info(f"Results saved to {filename}")

            elif action == "Intense Scan (-T4 -A)":
                output = system.runcmd(["nmap", "-T4", "-A", target])
                print(f"Intense Scan results for {target}:\n{output}")
                log.logger.info(f"Intense Scan results for {target}:\n{output}")

                save = questionary.confirm("Do you want to save the results?").ask()
                sure = questionary.confirm("Are you sure you want to save the results?").ask()

                if save and sure:
                    filename = questionary.text("Enter the filename to save the results:").ask()
                    with open(filename, "w") as f:
                        f.write(output)
                    print(f"Results saved to {filename}")
                    log.logger.info(f"Results saved to {filename}")

            elif action == "UDP Scan (-sU)":
                output = system.runcmd(["nmap", "-sU", target])
                print(f"UDP Scan results for {target}:\n{output}")
                log.logger.info(f"UDP Scan results for {target}:\n{output}")

                save = questionary.confirm("Do you want to save the results?").ask()
                sure = questionary.confirm("Are you sure you want to save the results?").ask()

                if save and sure:
                    filename = questionary.text("Enter the filename to save the results:").ask()
                    with open(filename, "w") as f:
                        f.write(output)
                    print(f"Results saved to {filename}")
                    log.logger.info(f"Results saved to {filename}")

            elif action == "Version Detection (-sV)":
                output = system.runcmd(["nmap", "-sV", target])
                print(f"Version Detection results for {target}:\n{output}")
                log.logger.info(f"Version Detection results for {target}:\n{output}")
                
                save = questionary.confirm("Do you want to save the results?").ask()
                sure = questionary.confirm("Are you sure you want to save the results?").ask()

                if save and sure:
                    filename = questionary.text("Enter the filename to save the results:").ask()
                    with open(filename, "w") as f:
                        f.write(output)
                    print(f"Results saved to {filename}")
                    log.logger.info(f"Results saved to {filename}")

            else:
                print(f"Unknown action: {action}")

    except RuntimeError as e:
        log.logger.error(f"Error running nmap scan on {target}: {str(e)}")
        print(str(e))