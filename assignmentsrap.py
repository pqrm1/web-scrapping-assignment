import json, requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

class NewsScrapper:
    def __init__(self):
        self.urls = [
            "https://english.nepalpress.com/",
            "https://kathmandupost.com/",
            
        ]
        self.fileName = 'Scrapped_News.json'
        self.links = []
        self.allData = []
        self.electionLingo = ['election', 'vote', 'voting']

    def gatherLinks(self, url):
        soup = BeautifulSoup(requests.get(url).text, 'html.parser')
        for link in soup.find_all('a'):
            href = link.get('href')
            if not href: continue
            href = urljoin(url, href)
            if (href.startswith(url)
                and any(w in href.lower() for w in self.electionLingo)
                and href not in self.links):
                self.links.append(href)

    def extractArticles(self, url):
        soup = BeautifulSoup(requests.get(url).text, 'html.parser')
        self.allData.append({
            'url': url,
            'title': soup.find('title').text.strip() if soup.find('title') else 'No Title',
            'content': ' '.join([p.text.strip() for p in soup.find_all('p')])
        })

    def run(self):
        for url in self.urls:
            self.gatherLinks(url)
        for link in self.links:
            self.extractArticles(link)
        with open(self.fileName, 'w') as f:
            json.dump(self.allData, f, indent=4)
        print(f"Scraped {len(self.allData)} articles from {len(self.links)} links.")

NewsScrapper().run()