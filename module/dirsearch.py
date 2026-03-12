import questionary
from core import system

def dirsearch(target):
    print(f"Running dirsearch on {target}...")
    try:
        output = system.runcmd(["dirsearch", "-u", target, "-e", "php,html,js"])
        print(f"Dirsearch results for {target}:\n{output}")

        save = questionary.confirm("Do you want to save the results?").ask()
        if save:
            filename = questionary.text("Enter the filename to save the results:").ask()
            with open(filename, "w") as f:
                f.write(output)
            print(f"Results saved to {filename}")

    except RuntimeError as e:
        print(str(e))