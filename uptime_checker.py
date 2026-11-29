import sys  # lets us set the exit code at the end
import requests  # sends the HTTP requests

# The apps we want to check
URLS = [
    "https://read-list-platform.vercel.app/",
    "https://forti-bank.vercel.app/",
    #"https://this-site-does-not-exist-12345.com", to test whether it still works incase of an error
]

# Give up on a site after 10 seconds
TIMEOUT_SECONDS = 10


def check_site(url):
    """Request one URL and return (is_up, status, seconds, reason)."""
    try:
        response = requests.get(url, timeout=TIMEOUT_SECONDS)
        seconds = response.elapsed.total_seconds()

        # Status codes below 400 mean the site responded normally
        is_up = response.status_code < 400
        reason = "OK" if is_up else "HTTP error"
        return is_up, response.status_code, seconds, reason

    # Order matters: check the most specific errors first
    except requests.exceptions.Timeout:
        # The server took longer than TIMEOUT_SECONDS to answer
        return False, None, None, "timeout"
    except requests.exceptions.SSLError:
        # Certificate problem (expired, wrong domain, etc.)
        return False, None, None, "ssl error"
    except requests.exceptions.ConnectionError:
        # DNS failure, refused connection, or no network
        return False, None, None, "connection/dns error"
    except requests.exceptions.RequestException:
        # Catch-all for any other requests problem
        return False, None, None, "request failed"


def main():
    all_up = True

    for url in URLS:
        is_up, status, seconds, reason = check_site(url)

        if is_up:
            print(f"UP    {url}  status={status}  time={seconds:.2f}s")
        else:
            all_up = False
            # Show "no response" when there is no status code to display
            shown_status = status if status is not None else "no response"
            print(f"DOWN  {url}  status={shown_status}  reason={reason}")

    # Exit 0 if everything is fine, 1 if anything failed
    sys.exit(0 if all_up else 1)


if __name__ == "__main__":
    main()
