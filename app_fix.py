import subprocess

def run_ping(ip_address):
    subprocess.run(["ping", "-c", "1", ip_address], check=True)
