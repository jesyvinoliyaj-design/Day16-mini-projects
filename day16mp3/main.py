class NewsPager:
    def __init__(self, headlines, page_size=3):
        self.headlines = headlines
        self.page_size = page_size
        self.page = 0

    def __iter__(self):
        return self

    def __next__(self):
        start = self.page * self.page_size
        end = start + self.page_size
        if start >= len(self.headlines):
            raise StopIteration
        self.page += 1
        return self.headlines[start:end]

news = [
    "Jesy wins coding hackathon",
    "Liya launches new AI startup",
    "Vino writes Python book",
    "John Kennedy opens tech hub",
    "Jonathan builds smart home system",
    "Jeyarani creates finance app",
    "Shiny Musmana develops chatbot",
    "Jeyakumar designs database system"
]

pager = NewsPager(news)
for page in pager:
    print("\nPage:", page)

