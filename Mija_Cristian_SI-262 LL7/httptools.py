import requests

BASE = "https://httpbin.org"
PATHS = ["/get", "/redirect/2", "/delay/1", "/status/404", "/delay/5"]
# Partea 1: parametri în URL
def search(params):
    r = requests.get(f"{BASE}/get", params=params)
    return r.json()["args"]


def search_url(params):
    r = requests.get(f"{BASE}/get", params=params)
    return r.url


# Partea 2: anteturi
def fetch_with_agent(agent):
    r = requests.get(f"{BASE}/headers", headers={"User-Agent": agent})
    return r.json()["headers"]["User-Agent"]


def default_agent():
    r = requests.get(f"{BASE}/headers")
    return r.json()["headers"]["User-Agent"]


# Partea 3: trimiterea datelor
def post_json(data):
    r = requests.post(f"{BASE}/post", json=data)
    return r.json()["json"]


def post_form(data):
    r = requests.post(f"{BASE}/post", data=data)
    return r.json()["form"]


# Partea 4: coduri de stare
def describe_status(code):
    r = requests.get(f"{BASE}/status/{code}")
    if 200 <= r.status_code < 300:
        return "succes"
    if 400 <= r.status_code < 500:
        return "eroare client"
    if 500 <= r.status_code < 600:
        return "eroare server"
    return f"alt cod ({r.status_code})"


def is_ok(code):
    r = requests.get(f"{BASE}/status/{code}")
    try:
        r.raise_for_status()
        return True
    except requests.HTTPError:
        return False


# Partea 5: redirecționări
def count_redirects(n):
    return len(r.history)


def final_url(n):
    r = requests.get(f"{BASE}/redirect/{n}")
    return r.url


def first_hop(n):
    r = requests.get(f"{BASE}/redirect/{n}", allow_redirects=False)
    return r.headers["Location"]


# Partea 6: sesiuni și cookie-uri
def cookie_demo(name, value):
    s = requests.Session()
    s.get(f"{BASE}/cookies/set", params={name: value})
    r = s.get(f"{BASE}/cookies")
    return r.json()["cookies"]


def no_session_demo(name, value):
    """Fă același lucru cu apeluri simple requests.get; returnează cookie-urile văzute de server."""
    requests.get(f"{BASE}/cookies/set", params={name: value})
    r = requests.get(f"{BASE}/cookies")
    return r.json()["cookies"]


# Partea 7: raportul final
def report(path):
    try:
        r = requests.get(f"{BASE}{path}", timeout=3)
        return {
            "status": r.status_code,
            "final_url": r.url,
            "redirects": len(r.history),
            "seconds": round(r.elapsed.total_seconds(), 2),
            "content_type": r.headers.get("Content-Type", ""),
        }
    except requests.RequestException as e:
        return {
            "status": None,
            "error": str(e),
        }


# Partea 8a (Bonus): autentificare
def check_login(user, password):
    try:
        r = requests.get(
            f"{BASE}/basic-auth/admin/secret",
            auth=(user, password),
            timeout=3,
        )
        return r.status_code == 200
    except requests.RequestException:
        return False