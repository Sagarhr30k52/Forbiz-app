from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup


def scrape_insurance_site():
    url = "https://www.insurancenews.com.au/"

    try:
        headers = {"User-Agent": "Mozilla/5.0"}  # Avoid blocking
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        story_links = []
        li_tags = soup.find_all(
            "li",
            class_="py-2 border-b border-dotted border-b-gray-200 text-lg pb-4",
        )

        for li_tag in li_tags:
            a_tag = li_tag.find("a", href=True)
            if a_tag:
                link = a_tag["href"]
                if link.startswith("/local/"):
                    full_link = (
                        url.rstrip("/") + "/" + link.lstrip("/")
                    )  # Ensure proper formatting
                    story_links.append(full_link)

        return story_links if story_links else None

    except requests.exceptions.RequestException as e:
        print(f"Error fetching {url}: {e}")
        return None


def scrape_insurance_sites():
    url = "https://www.insurancebusinessmag.com"

    try:
        headers = {"User-Agent": "Mozilla/5.0"}
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching {url}: {e}")
        return ""

    soup = BeautifulSoup(response.text, "html.parser")
    div_tags = soup.find_all("div", class_="home-spot-light__left__content")

    print(f"DEBUG: Found {len(div_tags)} div elements.")

    for div_tag in div_tags:
        a_tag = div_tag.find("a", href=True)
        if a_tag:
            full_link = urljoin(url, a_tag["href"])
            print("DEBUG: Extracted Link:", full_link)
            return full_link  # Return the first valid link immediately

    print("DEBUG: No valid link found.")
    return ""  # Return empty string instead of None


def extract_news_link(link):
    print(f"DEBUG: Extracting news link for {link}")
    if link.startswith("https://www.insurancebusinessmag.com"):
        return scrape_insurance_sites()
    if link.startswith("https://www.insurancenews.com.au"):
        return scrape_insurance_site()

    return None
