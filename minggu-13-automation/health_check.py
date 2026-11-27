import os
import sys
import requests
from dotenv import load_dotenv

load_dotenv()
BASE_URL = os.getenv("BASE_URL")

def check_staging_health(url: str, timeout: int = 15) -> None:
    if not url:
        print("GALAT: Variabel BASE_URL belum diatur.")
        sys.exit(1)

    target_url = f"{url.rstrip('/')}/login"
    try:
        response = requests.get(target_url, timeout=timeout)
        if response.status_code == 200:
            print(f"SUKSES: Aplikasi staging siap di {target_url} (HTTP 200).")
        else:
            print(f"GAGAL: Status HTTP {response.status_code} dari {target_url}.")
            sys.exit(1)
    except requests.exceptions.RequestException as exc:
        print(f"GAGAL: Tidak dapat terhubung ke staging ({exc}).")
        sys.exit(1)

if __name__ == "__main__":
    check_staging_health(BASE_URL)