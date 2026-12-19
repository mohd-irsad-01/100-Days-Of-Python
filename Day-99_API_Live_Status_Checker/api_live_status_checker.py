import urllib.request
import urllib.error
import time


def check_api(url):
    try:
        start_time = time.time()

        response = urllib.request.urlopen(url, timeout=10)

        end_time = time.time()

        print("\n===== API STATUS REPORT =====")
        print("Status Code:", response.status)
        print("Status: Online")
        print(f"Response Time: {(end_time - start_time) * 1000:.2f} ms")

        response.close()

    except urllib.error.HTTPError as error:
        print("\nStatus Code:", error.code)
        print("Status: Server responded with an HTTP error.")

    except Exception as error:
        print("\nStatus: Offline or unreachable")
        print("Error:", error)


def main():
    print("===== API LIVE STATUS CHECKER =====")

    url = input("Enter API URL: ").strip()

    if not url.startswith(("http://", "https://")):
        print("Invalid URL. Enter HTTP or HTTPS URL.")
        return

    check_api(url)


if __name__ == "__main__":
    main()
