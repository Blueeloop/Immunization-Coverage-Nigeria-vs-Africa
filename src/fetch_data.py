from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"

SOURCES = {
    "wuenic_dtp3.csv": "https://ourworldindata.org/grapher/share-of-children-immunized-dtp3.csv?v=1&csvType=full&useColumnShortNames=false",
    "wuenic_mcv1.csv": "https://ourworldindata.org/grapher/share-of-children-vaccinated-against-measles.csv?v=1&csvType=full&useColumnShortNames=false",
    "nga_dhs_2023_24_pr157.pdf": "https://dhsprogram.com/pubs/pdf/PR157/PR157.pdf",
    "nigeria_adm1.geojson": "https://media.githubusercontent.com/media/wmgeolab/geoBoundaries/9469f09/releaseData/gbOpen/NGA/ADM1/geoBoundaries-NGA-ADM1.geojson",
}


def fetch(name: str, url: str) -> None:
    destination = RAW / name
    if destination.exists() and destination.stat().st_size > 1000:
        print(f"Exists: {name}")
        return
    response = requests.get(
        url,
        timeout=120,
        headers={"User-Agent": "30-days-of-data/1.0"},
    )
    response.raise_for_status()
    RAW.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(response.content)
    print(f"Downloaded: {name} ({destination.stat().st_size / 1_000_000:.1f} MB)")


def main() -> None:
    RAW.mkdir(parents=True, exist_ok=True)
    for name, url in SOURCES.items():
        fetch(name, url)


if __name__ == "__main__":
    main()
