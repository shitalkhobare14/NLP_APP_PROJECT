import nlpcloud
class API:
    def sentiment_analysis(self,text):
        print('In sentiment Analysis')
        client = nlpcloud.Client("gpt-oss-120b", "762abfa0c28629300add4a1514746e94ed1a151c", gpu=True)
        response = client.sentiment(text)
        return response

