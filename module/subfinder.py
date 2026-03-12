import questionary
from core import log

def subfinder(target):
    print(f"Running subfinder on {target}...")
    log.logger.info(f"Starting subfinder scan on {target}")
    try:
        log.logger.info(f"Running subfinder scan on {target}")
        output = system.runcmd(["subfinder", "-d", target, "-o", "subfinder_results.txt"])
        print(f"Subfinder results for {target}:\n{output}")
        log.logger.info(f"Subfinder results for {target}:\n{output}")

        save = questionary.confirm("Do you want to save the results?").ask()
        sure = questionary.confirm("Are you sure you want to save the results?").ask()

        if save and sure:
            log.logger.info(f"Results saved to {filename}")
            filename = questionary.text("Enter the filename to save the results:").ask()
            with open(filename, "w") as f:
                f.write(output)
            print(f"Results saved to {filename}")

    except RuntimeError as e:
        log.logger.error(f"Error running subfinder scan on {target}: {str(e)}")
        print(str(e))