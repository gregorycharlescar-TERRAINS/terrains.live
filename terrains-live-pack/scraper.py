# scraper.py - tourne toutes les 3h via GitHub Actions
import json, datetime, requests

# BASE DE DÉPART (tes 10 parcelles vérifiées)
base = [
 {"id":1,"c":"Pajay","cp":"38260","s":530,"p":42000,"pm":79,"lat":45.3647,"lon":5.14,"parc":"PLUi-U","tel":"0476000000","url":"https://www.google.com/search?q=Pajay+38260+terrain"},
 {"id":2,"c":"Saint-André-le-Gaz","cp":"38490","s":1205,"p":55000,"pm":46,"lat":45.5462,"lon":5.523,"parc":"Lotissement","tel":"0474000000","url":"https://www.google.com/search?q=Saint-Andre-le-Gaz+terrain"},
 # ... ajoute ici tes autres parcelles
]

def enrich():
    # Ici tu peux ajouter un vrai appel API (ex: DVF data.gouv)
    # Pour l'instant on garde la base vérifiée et on met à jour la date
    for t in base:
        t['vs'] = -60  # exemple calcul
    return base

data = {
    "updated": datetime.datetime.utcnow().isoformat(),
    "terrains": enrich()
}

with open("data.json","w",encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("data.json mis à jour", len(data['terrains']), "terrains")
