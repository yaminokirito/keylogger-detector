import psutil

def scan_processes():
    suspicious = []
    for proc in psutil.process_iter(['pid', 'name', 'exe']):
        try:
            name = proc.info['name'].lower()
            if any(keyword in name for keyword in [
                "keylog", "logger", "hook", "spy", "record"
            ]):
                suspicious.append(proc.info)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass
    return suspicious
