"""Outil PC : régénère stations/strasbourg.json depuis l'API de la CTS.

Utilisation, depuis la racine du projet :
    CTS_TOKEN=... python3 outils/maj_strasbourg.py
"""
import json, os, requests

URL = 'https://api.cts-strasbourg.eu/v1/siri/2.0/stoppoints-discovery?includeLinesDestinations=true'
# Nominatim refuse (403) le User-Agent par défaut de requests
USER_AGENT = 'GuessTheStation/0.3'


def convert_stopList(data):
    res = []
    stopNames = []
    for d in data["StopPointsDelivery"]["AnnotatedStopPointRef"]:
        istram = False
        if "Lines" not in d:
            continue
        for l in d["Lines"]:
            if l["Extension"]["RouteType"] == "tram":
                istram = True
                break
        if istram:
            if d["StopName"] not in stopNames:
                newadd = {}
                newadd["StopPointRef"] = d["StopPointRef"].split("_")[0]
                newadd["StopName"] = d["StopName"]
                newadd["Longitude"] = d["Location"]["Longitude"]
                newadd["Latitude"] = d["Location"]["Latitude"]
                newadd["LogicalStopCode"] = d["Extension"]["LogicalStopCode"]
                newadd["Lines"] = []
                for l in d["Lines"]:
                    if l["LineRef"] not in newadd["Lines"]:
                        newadd["Lines"].append(l["LineRef"])

                if d["StopPointRef"].split("_")[0] in ["ARBRI","CITAD","PRRHI"]:
                    newadd["Lines"] = ['D']

                stopNames.append(d["StopName"])
                res.append(newadd)
            else:
                index = -1
                for i in range(len(res)):
                    if res[i]["StopName"] == d["StopName"]:
                        index = i
                        break
                if index == -1:
                    print("how ???")
                    print(d["StopPointRef"])
                for l in d["Lines"]:
                    if l["LineRef"] not in res[index]["Lines"]:
                        res[index]["Lines"].append(l["LineRef"])
    for r in res:
        response = requests.get(f"https://nominatim.openstreetmap.org/reverse?format=json&lat={r['Latitude']}&lon={r['Longitude']}", headers={'User-Agent': USER_AGENT})
        if response.status_code == requests.codes.ok:
            jsn = response.json()
            if "city" in jsn["address"]:
                r["Ville"] = jsn["address"]["city"]
            elif "town" in jsn["address"]:
                r["Ville"] = jsn["address"]["town"]
            elif "postcode" in jsn["address"] and jsn["address"]["postcode"] == "67300":
                r["Ville"] = "Schiltigheim"
            else:
                r["Ville"] = "Strasbourg"
        else:
            print("Failed to get data")
            print(r)
    return res


if __name__ == '__main__':
    reponse = requests.get(URL, auth=(os.environ['CTS_TOKEN'], ''))
    reponse.raise_for_status()
    stations = convert_stopList(reponse.json())
    with open('stations/strasbourg.json', 'w', encoding='utf8') as f:
        json.dump(stations, f, ensure_ascii=False, indent=1)
    print(len(stations), 'stations')
