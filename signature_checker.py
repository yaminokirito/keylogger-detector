import psutil

KEYLOG_LIBS = [
    "pyhook",
    "keyboard",
    "pynput"
]

def check_signatures():
    flagged = []
    for proc in psutil.process_iter(['pid', 'name']):
        try:
            files = proc.open_files()
            for f in files:
                for lib in KEYLOG_LIBS:
                    if lib in f.path.lower():
                        flagged.append({
                            "pid": proc.pid,
                            "name": proc.name(),
                            "library": lib
                        })
        except:
            pass
    return flagged
