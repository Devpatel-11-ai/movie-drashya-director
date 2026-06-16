def genre_mapper(idea: str) -> str:
    text=idea.lower()
    if any(w in text for w in ["space","future","robot","ai"]): return "Science Fiction"
    if any(w in text for w in ["love","relationship","heart"]): return "Romantic Drama"
    if any(w in text for w in ["crime","murder","detective"]): return "Crime Thriller"
    return "Epic Drama"

def rating_prediction(idea: str) -> dict:
    base=min(9.1,7.0+len(idea.split())/250)
    return {"imdb":round(base,1),"rotten_tomatoes":min(96,int(base*10))}

def budget_estimator(genre: str) -> int:
    return {"Science Fiction":75000000,"Crime Thriller":20000000,"Romantic Drama":12000000,"Epic Drama":30000000}.get(genre,25000000)
