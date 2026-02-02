import re
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
import nltk
nltk.download('stopwords')
text = "The quick, BROWN foxes...they are JUMPING over 10 lazy dogs!"
text = text.lower()
text = re.sub(r'[^a-z\s]', '', text)
tokens = text.split()
stop_words = set(stopwords.words('english'))
filtered_tokens = [word for word in tokens if word not in stop_words]
stemmer = PorterStemmer()
final_tokens = [stemmer.stem(word) for word in filtered_tokens]
print("Final Output:")
print(final_tokens)
