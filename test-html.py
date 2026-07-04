from html.parser import HTMLParser
class MyHTMLParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = []
    def handle_starttag(self, tag, attrs):
        if tag not in ['img', 'br', 'hr', 'input', 'meta', 'link']:
            self.tags.append(tag)
    def handle_endtag(self, tag):
        if tag not in ['img', 'br', 'hr', 'input', 'meta', 'link']:
            if self.tags and self.tags[-1] == tag:
                self.tags.pop()
            else:
                pass
parser = MyHTMLParser()
with open('/home/user/server-site/index.html', 'r') as f:
    parser.feed(f.read())
print("Unclosed tags:", parser.tags)
