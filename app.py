from sklearn.pipeline import make_pipeline
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

def predict(text):
    samples=['win cash prize now','claim free reward','urgent lottery winner','free offer click now','meeting at noon','please send report','see you tomorrow','family dinner tonight']
    model=make_pipeline(CountVectorizer(),MultinomialNB())
    model.fit(samples,['spam']*4+['ham']*4)
    return model.predict([text])[0]

if __name__=='__main__':
    print(predict(input('Message: ')))
