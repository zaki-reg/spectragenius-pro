#!/usr/bin/env python3
"""
Download and integrate open-source spectral databases
"""

import requests
import json
from pathlib import Path
from typing import Dict
import zipfile
import io


class DatabaseDownloader:
    """Download open-source polymer databases"""

    DATABASES = {
        "ftir_plastics": {
            "name": "FTIR-Plastics Database",
            "url": "https://zenodo.org/record/5747948/files/FTIR_Plastics_database.zip",
            "description": "6000+ FTIR spectra of 6 major plastics",
            "citation": "Renner et al., (2021). Zenodo. https://doi.org/10.5281/zenodo.5747948",
        },
        "openspecy": {
            "name": "OpenSpecy Community Library",
            "url": "https://api.openspecy.org/spectra",
            "description": "Community-contributed spectral library",
            "citation": "Cowger et al., (2021). OpenSpecy",
        },
    }

    @staticmethod
    def download_ftir_plastics():
        """Download FTIR-Plastics database from Zenodo"""
        print("\n📥 Downloading FTIR-Plastics Database...")
        print("   This may take several minutes (~200MB)")

        url = DatabaseDownloader.DATABASES["ftir_plastics"]["url"]

        try:
            response = requests.get(url, stream=True, timeout=300)
            response.raise_for_status()

            # Extract ZIP
            with zipfile.ZipFile(io.BytesIO(response.content)) as zip_file:
                extract_path = Path("databases/ftir_plastics")
                extract_path.mkdir(parents=True, exist_ok=True)
                zip_file.extractall(extract_path)

            print(f"   ✅ Downloaded and extracted to databases/ftir_plastics/")
            return True

        except Exception as e:
            print(f"   ❌ Failed to download: {e}")
            print(f"   💡 Manual download: {url}")
            return False

    @staticmethod
    def download_openspecy_sample():
        """Download sample from OpenSpecy API"""
        print("\n📥 Connecting to OpenSpecy API...")

        url = "https://api.openspecy.org/spectra"

        try:
            # Get first 100 spectra as sample
            response = requests.get(
                url, params={"limit": 100, "spectrum_type": "ftir"}, timeout=30
            )
            response.raise_for_status()

            data = response.json()

            # Save sample
            output_path = Path("databases/openspecy_sample.json")
            with output_path.open("w") as f:
                json.dump(data, f, indent=2)

            print(f"   ✅ Downloaded {len(data.get('spectra', []))} sample spectra")
            print(f"   💡 Full API access: https://openspecy.org")
            return True

        except Exception as e:
            print(f"   ❌ Failed to connect: {e}")
            print(f"   💡 Visit: https://openspecy.org for manual access")
            return False

    @staticmethod
    def create_nist_instructions():
        """Create instructions for NIST database access"""
        instructions = """
# NIST WebBook Database Access

## Overview
The NIST Chemistry WebBook provides access to 16,000+ IR spectra.

## Access Methods:

### 1. Web Interface
Visit: https://webbook.nist.gov/chemistry/
- Search by chemical name or CAS number
- Download individual spectra in JCAMP-DX format

### 2. API Access (Limited)
- Programmatic access available for some data
- Requires proper attribution

### 3. Bulk Download
- Contact NIST for bulk data licensing
- Email: data@nist.gov

## Integration with SpectraGenius Pro:

1. Download JCAMP-DX files from NIST
2. Place in: databases/nist/
3. Run: python scripts/import_jcamp.py

## Citation:
NIST Chemistry WebBook, NIST Standard Reference Database Number 69,
Eds. P.J. Linstrom and W.G. Mallard, National Institute of Standards 
and Technology, Gaithersburg MD, 20899, https://doi.org/10.18434/T4D303
"""

        output_path = Path("databases/NIST_ACCESS_INSTRUCTIONS.txt")
        output_path.write_text(instructions)
        print("\n📝 Created NIST access instructions")
        print(f"   📁 See: {output_path}")


def main():
    """Main execution"""
    print("=" * 70)
    print("  Open-Source Database Downloader")
    print("=" * 70)

    # Create databases directory
    Path("databases").mkdir(exist_ok=True)

    # Option 1: FTIR-Plastics (Zenodo)
    print("\n1️⃣  FTIR-Plastics Database")
    print("   📊 6,000+ spectra of 6 major plastics (PET, HDPE, PVC, LDPE, PP, PS)")
    print("   📦 Size: ~200MB")
    choice = input("   Download? (y/n): ").strip().lower()

    if choice == "y":
        DatabaseDownloader.download_ftir_plastics()
    else:
        print("   ⏭️  Skipped")

    # Option 2: OpenSpecy Sample
    print("\n2️⃣  OpenSpecy Community Library")
    print("   📊 Community-contributed spectra")
    print("   📦 Size: Small sample (100 spectra)")
    choice = input("   Download sample? (y/n): ").strip().lower()

    if choice == "y":
        DatabaseDownloader.download_openspecy_sample()
    else:
        print("   ⏭️  Skipped")

    # Option 3: NIST Instructions
    print("\n3️⃣  NIST Chemistry WebBook")
    print("   📊 16,000+ IR spectra")
    print("   📦 Requires manual download")
    DatabaseDownloader.create_nist_instructions()

    print("\n" + "=" * 70)
    print("  Download Process Complete!")
    print("=" * 70)


if __name__ == "__main__":
    main()
