import pandas as pd
from sqlalchemy import create_engine
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import cross_val_score, StratifiedKFold

engine = create_engine("postgresql+psycopg2://ml:ml_pass@localhost:5432/mlproject")
df = pd.read_sql("SELECT text, label FROM comments", engine)

pipe = Pipeline([
    ("tfidf", TfidfVectorizer(ngram_range=(1, 2))), ("nb", MultinomialNB()),
])

cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
scores = cross_val_score(pipe, df.text, df.label, cv=cv)
print("CV accuracy:", scores.mean().round(4), scores.round(4))

pipe.fit(df.text, df.label)

hard = [
    ("В конце выясняется, что Нео и есть тот самый избранный.", "spoiler"),
    ("Мне очень понравилась игра актёров, но когда убили героиню, я плакал.", "spoiler"),
    ("Дэвид с самого начала был мёртв, мы всё время смотрели на призрака.", "spoiler"),
    ("Оказалось, что сеанс длится три часа, я устал.", "no_spoiler"),
    ("Главный герой в начале мне не понравился, но актёр играет отлично.", "no_spoiler"),
    ("Фильм захватывает, снято красиво, рекомендую всем.", "no_spoiler"),
]
texts, labels = zip(*hard)
preds = pipe.predict(texts)
for t, y, p in zip(texts, labels, preds):
    print("OK " if y == p else "BAD", y, "->", p, "|", t[:50])
print("hard accuracy:", sum(y == p for y, p in zip(labels, preds)) / len(hard))