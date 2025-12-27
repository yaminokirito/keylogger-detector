from process_scanner import scan_processes
from signature_checker import check_signatures

print("\n🛡️ Keylogger Detector Started\n")

sus_processes = scan_processes()
sig_matches = check_signatures()

if not sus_processes and not sig_matches:
    print("✅ No suspicious keylogging activity detected.")
else:
    print("⚠️ Potential Threats Found:\n")

    for p in sus_processes:
        print(f"[Process] {p['name']} (PID: {p['pid']})")

    for s in sig_matches:
        print(f"[Library] {s['name']} (PID: {s['pid']}) → {s['library']}")
