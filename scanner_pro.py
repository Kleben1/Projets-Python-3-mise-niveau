import socket
import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime

def scanport(ip, port):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(0.5)
            result = s.connect_ex((ip, port))
            if result == 0:
               return port
    except Exception:
        pass
    return None

def main():
    parser = argparse.ArgumentParser(description="Scanner de ports TCP")
    parser.add_argument("target", help="IP ou nom d'hôte de la cible")
    parser.add_argument("-p", "--ports", default="1-1024", help="Plage de ports (ex: 1-1000)")
    parser.add_argument("-t", "--threads", type=int, default=100, help="Nombre de threads (vitesse)")

    args = parser.parse_args()

    start_port, end_port = map(int, args.ports.split("-"))
    ports_to_scan = range(start_port, end_port + 1)

    print(f"\n--- Scan lancé sur {args.target} à {datetime.now().strftime('%H:%M:%S')} ---")

    open_ports = []
    with ThreadPoolExecutor(max_workers=args.threads) as executor:
        futures = [executor.submit(scanport, args.target, p) for p in ports_to_scan]

        for future in futures:
            res = future.result()
            if res:
                print(f"[+] Port {res} est OUVERT")
                open_ports.append(res)


    print(f"\nScan terminé. {len(open_ports)} ports ouverts trouvés.")
    print(f"\n--- Scan terminé à {datetime.now().strftime('%H:%M:%S')} ---")


if __name__ == "__main__":
    main()
