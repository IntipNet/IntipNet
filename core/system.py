import subprocess

def runcmd(cmd):
    result = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if result.returncode != 0:
        raise RuntimeError(f"Command '{cmd}' failed with error: {result.stderr}")
    return result.stdout.strip()