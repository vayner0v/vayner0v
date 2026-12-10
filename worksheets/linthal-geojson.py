"""Write the Linthal classroom map to standard output. Requires Python 3 and curl."""

from datetime import datetime, timezone
import json
from math import asin, cos, radians, sin, sqrt
import subprocess
import sys
import xml.etree.ElementTree as ET

EVENT_ID = "smi:ch.ethz.sed/sc3a/2017epaqsp"
JANUARY_2018_ORIGIN = "smi:ch.ethz.sed/sc3a/origin/NLL.20180122172800.718443.96132"
EVENT_URL = (
    "https://eida.ethz.ch/fdsnws/event/1/query?"
    "eventid=smi%3Ach.ethz.sed%2Fsc3a%2F2017epaqsp&format=xml"
)
PLACE_URL = (
    "https://api3.geo.admin.ch/rest/services/api/SearchServer?"
    "type=locations&searchText=Linthal&origins=gazetteer&limit=3&lang=de&sr=4326"
)
STATION_URL = (
    "https://data.sbb.ch/api/explore/v2.1/catalog/datasets/"
    "dienststellen-gemass-opentransportdataswiss/records?where=number%3D8503239"
    "&select=number%2Cdesignationofficial%2Cmeansoftransport%2Cgeopos%2Cvalidfrom&limit=2"
)
SED = "Swiss Seismological Service at ETH Zurich (SED)"
RAIL = "Federal Office of Transport / SBB Infrastructure · data.sbb.ch · opentransportdata.swiss · ©swisstopo"
AUTHOR = "Edward Amirain, Vaynerov Technologies"
EARTH_RADIUS_KM = 6371.0088
NS = {"": "http://quakeml.org/xmlns/bed/1.2"}


def fetch(url):
    return subprocess.check_output(
        ["curl", "-q", "--compressed", "--fail", "--silent", "--show-error",
         "--max-time", "30", url]
    )


def only(matches, label):
    items = list(matches)
    if len(items) != 1:
        raise ValueError(f"Expected one {label}, found {len(items)}")
    return items[0]


def coordinates(longitude, latitude):
    lon, lat = float(longitude), float(latitude)
    if not (-180 <= lon <= 180 and -90 <= lat <= 90):
        raise ValueError("Coordinates outside the longitude/latitude range")
    return [lon, lat]


def horizontal_km(start, end):
    lon1, lat1 = map(radians, start)
    lon2, lat2 = map(radians, end)
    a = sin((lat2 - lat1) / 2) ** 2 + cos(lat1) * cos(lat2) * sin((lon2 - lon1) / 2) ** 2
    return 2 * EARTH_RADIUS_KM * asin(sqrt(min(1, a)))


def feature(identifier, kind, positions, name, **metadata):
    return {"type": "Feature", "id": identifier,
            "geometry": {"type": kind, "coordinates": positions},
            "properties": {"name": name, **metadata}}


def build_map():
    root = ET.fromstring(fetch(EVENT_URL))
    event = only((e for e in root.findall(".//event", NS) if e.get("publicID") == EVENT_ID), "event")
    origin = only((o for o in event.findall("origin", NS) if o.get("publicID") == JANUARY_2018_ORIGIN),
                  "January 2018 origin for the worksheet")
    epicentre = coordinates(origin.findtext("longitude/value", namespaces=NS),
                            origin.findtext("latitude/value", namespaces=NS))

    places = json.loads(fetch(PLACE_URL))["results"]
    label = only((p["attrs"] for p in places if p["id"] == 303652 and
                  p["attrs"]["objectclass"] == "TLM_SIEDLUNGSNAME" and
                  p["attrs"]["detail"] == "linthal glarus sued"), "Linthal settlement label")
    place = coordinates(label["lon"], label["lat"])

    stations = json.loads(fetch(STATION_URL))["results"]
    station = only((s for s in stations if s["number"] == 8503239 and
                    s["designationofficial"] == "Linthal" and s["meansoftransport"] == "TRAIN"),
                   "Linthal railway station")
    rail = coordinates(station["geopos"]["lon"], station["geopos"]["lat"])

    features = [
        feature("epicentre", "Point", epicentre, "Epizentrum / Épicentre", source=EVENT_URL,
                credit=SED, origin_id=JANUARY_2018_ORIGIN,
                origin_created=origin.findtext("creationInfo/creationTime", namespaces=NS)),
        feature("locality", "Point", place, "Ortsname / Nom de localité", source=PLACE_URL,
                credit="©swisstopo", record_id=303652),
        feature("station", "Point", rail, "Bahnhof / Gare", source=STATION_URL,
                credit=RAIL, record_id=8503239, valid_from=station["validfrom"]),
    ]
    for target in features[1:]:
        end = target["geometry"]["coordinates"]
        properties = target["properties"]
        features.append(feature(
            "to-" + target["id"], "LineString", [epicentre, end],
            "Epizentrum / Épicentre → " + properties["name"],
            distance_km=round(horizontal_km(epicentre, end), 3),
            method="Great-circle distance on a sphere", radius_km=EARTH_RADIUS_KM,
            author=AUTHOR, credit=f"{SED} · {properties['credit']}",
        ))
    return {"type": "FeatureCollection", "features": features, "author": AUTHOR,
            "credit": f"{SED} · {RAIL}", "retrieved_utc": datetime.now(timezone.utc).isoformat()}


if __name__ == "__main__":
    try:
        result = build_map()
    except (OSError, ValueError, TypeError, KeyError, ET.ParseError, subprocess.CalledProcessError) as error:
        sys.exit(f"Could not create the Linthal map: {error}")
    print(json.dumps(result, ensure_ascii=False, indent=2))
