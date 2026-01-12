import requests


def read_file(path: str) -> str:
    """
    Reads local file or GitHub raw URL.
    """
    if path.startswith("http"):
        return read_from_url(path)
    else:
        return read_local_file(path)


def read_local_file(path: str) -> str:
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def read_from_url(url: str) -> str:
    """
    Converts GitHub blob URL to raw content and downloads it.
    """
    if "github.com" in url and "/blob/" in url:
        url = url.replace("github.com", "raw.githubusercontent.com")
        url = url.replace("/blob/", "/")

    response = requests.get(url)

    if response.status_code != 200:
        raise Exception("Failed to download file from URL")

    return response.text
