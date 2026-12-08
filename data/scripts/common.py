"""Shared helpers for the data pipeline. Standard library only."""
import json
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "public" / "data" / "water"
UA = "upstream-utah-data-pipeline"


def get_json(url, params=None, retries=4, timeout=120):
    if params:
        url = url + "?" + urllib.parse.urlencode(params)
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                data = json.load(r)
            if isinstance(data, dict) and "error" in data:
                raise RuntimeError(f"{url}: {data['error']}")
            return data
        except Exception:
            if attempt == retries - 1:
                raise
            time.sleep(2 ** attempt)


def arcgis_query(layer_url, where, out_fields="*", page=1000):
    """Page through an ArcGIS FeatureServer layer, returning GeoJSON features in WGS84."""
    feats, offset = [], 0
    while True:
        data = get_json(layer_url + "/query", {
            "where": where, "outFields": out_fields, "outSR": 4326,
            "returnGeometry": "true", "orderByFields": "OBJECTID" if "OBJECTID" in out_fields or out_fields == "*" else "",
            "resultOffset": offset, "resultRecordCount": page, "f": "geojson",
        })
        batch = data.get("features", [])
        feats.extend(batch)
        if len(batch) < page and not data.get("properties", {}).get("exceededTransferLimit"):
            break
        offset += len(batch)
        if not batch:
            break
    return feats


def _round(coords, nd):
    if isinstance(coords[0], (int, float)):
        return [round(c, nd) for c in coords]
    return [_round(c, nd) for c in coords]


def write_geojson(name, features, meta, nd=5):
    for f in features:
        g = f.get("geometry")
        if g and g.get("coordinates"):
            g["coordinates"] = _round(g["coordinates"], nd)
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / name
    fc = {"type": "FeatureCollection", "metadata": meta, "features": features}
    path.write_text(json.dumps(fc, separators=(",", ":")))
    print(f"wrote {path.relative_to(ROOT)}: {len(features)} features, {path.stat().st_size/1e6:.2f} MB")
    return path


def today():
    return time.strftime("%Y-%m-%d")
