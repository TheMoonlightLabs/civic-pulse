#!/usr/bin/env python3
import argparse
import json
import urllib.parse
import urllib.request

BASE_URL = "https://an-lin-civic-pulse.moonlightlabs.workers.dev"

def fetch_json(path: str) -> dict:
    req = urllib.request.Request(f"{BASE_URL}{path}", headers={"Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))

def main():
    parser = argparse.ArgumentParser(description="Civic Pulse CLI")
    sub = parser.add_subparsers(dest="cmd", required=True)

    c = sub.add_parser("climate", help="Fetch live climate data")
    c.add_argument("--lat", default="38.9072")
    c.add_argument("--lon", default="-77.0369")

    g = sub.add_parser("gov", help="Fetch US Federal Register documents")
    g.add_argument("--query", default="climate")

    args = parser.parse_args()
    if args.cmd == "climate":
        data = fetch_json(f"/climate?lat={urllib.parse.quote(args.lat)}&lon={urllib.parse.quote(args.lon)}")
    else:
        data = fetch_json(f"/gov?q={urllib.parse.quote(args.query)}")
    print(json.dumps(data, indent=2))

if __name__ == "__main__":
    main()
