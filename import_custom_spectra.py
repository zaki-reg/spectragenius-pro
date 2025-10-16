#!/usr/bin/env python3
"""
Import custom spectra from CSV files into database format
"""

import pandas as pd
import numpy as np
import json
from pathlib import Path
from typing import List, Dict


class CustomSpectraImporter:
    """Import custom FTIR/XRD spectra"""

    @staticmethod
    def import_csv_folder(folder_path: str, polymer_name: str, technique: str = "FTIR"):
        """
        Import all CSV files from a folder

        CSV Format expected:
        wavenumber,intensity
        400,0.123
        401,0.145
        ...
        """
        folder = Path(folder_path)

        if not folder.exists():
            print(f"❌ Folder not found: {folder}")
            return None

        database = {
            "name": f"Custom {polymer_name} Library",
            "description": f"Imported from {folder}",
            "version": "1.0.0",
            "technique": technique,
            "spectra": [],
        }

        csv_files = list(folder.glob("*.csv"))

        if not csv_files:
            print(f"❌ No CSV files found in {folder}")
            return None

        print(f"\n📂 Found {len(csv_files)} CSV files")

        for idx, csv_file in enumerate(csv_files, 1):
            try:
                # Read CSV
                df = pd.read_csv(csv_file)

                # Assume first column is wavenumber, second is intensity
                wavenumbers = df.iloc[:, 0].values
                intensities = df.iloc[:, 1].values

                spectrum_entry = {
                    "id": f"{polymer_name}_{idx:03d}",
                    "polymer": polymer_name,
                    "technique": technique,
                    "wavenumbers": wavenumbers.tolist(),
                    "intensities": intensities.tolist(),
                    "metadata": {
                        "source_file": csv_file.name,
                        "import_date": "2025-10-16",
                    },
                }

                database["spectra"].append(spectrum_entry)
                print(f"   ✅ Imported: {csv_file.name}")

            except Exception as e:
                print(f"   ❌ Failed to import {csv_file.name}: {e}")

        # Set common wavenumbers from first spectrum
        if database["spectra"]:
            database["common_wavenumbers"] = database["spectra"][0]["wavenumbers"]

        return database

    @staticmethod
    def create_sample_csv(output_folder: str = "sample_spectra"):
        """Create sample CSV files for testing"""
        output_path = Path(output_folder)
        output_path.mkdir(exist_ok=True)

        wavenumbers = np.arange(400, 4001, 4)

        # Create sample HDPE spectrum
        intensities = (
            np.sin(wavenumbers / 200) + 0.5 + 0.1 * np.random.randn(len(wavenumbers))
        )
        intensities = (intensities - intensities.min()) / (
            intensities.max() - intensities.min()
        )

        df = pd.DataFrame({"wavenumber": wavenumbers, "intensity": intensities})

        df.to_csv(output_path / "sample_hdpe_001.csv", index=False)
        print(f"✅ Created sample CSV in {output_path}/")


def main():
    """Main execution"""
    print("=" * 70)
    print("  Custom Spectra Importer")
    print("=" * 70)

    print("\nOptions:")
    print("1. Import CSV files from folder")
    print("2. Create sample CSV files")

    choice = input("\nSelect option (1/2): ").strip()

    if choice == "1":
        folder_path = input("Enter folder path: ").strip()
        polymer_name = input("Enter polymer name (e.g., HDPE): ").strip().upper()
        technique = input("Technique (FTIR/XRD) [FTIR]: ").strip().upper() or "FTIR"

        database = CustomSpectraImporter.import_csv_folder(
            folder_path, polymer_name, technique
        )

        if database:
            output_path = Path(f"databases/{polymer_name.lower()}_custom_library.json")
            with output_path.open("w") as f:
                json.dump(database, f, indent=2)

            print(f"\n✅ Database created: {output_path}")
            print(f"📊 Total spectra: {len(database['spectra'])}")

    elif choice == "2":
        CustomSpectraImporter.create_sample_csv()

    else:
        print("Invalid choice")


if __name__ == "__main__":
    main()
