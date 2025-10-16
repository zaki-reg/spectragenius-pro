#!/usr/bin/env python3
"""
Create comprehensive polymer reference database
Includes common polymers with realistic FTIR spectral features
"""

import json
import numpy as np
from pathlib import Path


class PolymerDatabaseCreator:
    """Create realistic polymer reference spectra"""

    @staticmethod
    def create_realistic_ftir_spectrum(
        polymer_type: str, wavenumbers: np.ndarray
    ) -> np.ndarray:
        """
        Generate realistic FTIR spectrum for common polymers
        Based on characteristic absorption bands
        """
        intensities = np.zeros_like(wavenumbers, dtype=float)

        # Define characteristic peaks for each polymer
        polymer_peaks = {
            "HDPE": [
                (2916, 100, 20),  # C-H stretch
                (2848, 90, 20),  # C-H stretch
                (1472, 40, 15),  # CH2 bending
                (730, 50, 25),  # CH2 rocking
                (720, 45, 20),  # CH2 rocking
            ],
            "LDPE": [
                (2918, 95, 22),
                (2850, 85, 22),
                (1464, 45, 18),
                (1377, 25, 15),
                (720, 48, 22),
            ],
            "PP": [
                (2950, 100, 25),  # CH3 asymmetric
                (2918, 95, 22),  # CH2 stretch
                (2868, 70, 20),  # CH3 symmetric
                (1456, 55, 18),  # CH2 bending
                (1376, 50, 16),  # CH3 symmetric
                (1167, 45, 20),  # C-C stretch
                (998, 40, 18),
                (841, 35, 15),
            ],
            "PET": [
                (2966, 40, 15),  # CH2 stretch
                (1714, 100, 20),  # C=O stretch (strong)
                (1240, 80, 25),  # C-O stretch
                (1095, 70, 22),  # C-O stretch
                (1016, 60, 20),
                (872, 45, 18),
                (722, 50, 20),
            ],
            "PVC": [
                (2918, 50, 20),  # CH2 stretch
                (1426, 45, 18),  # CH2 bending
                (1330, 40, 16),
                (1254, 55, 20),  # C-Cl stretch
                (1100, 48, 22),
                (960, 42, 18),
                (690, 60, 25),  # C-Cl stretch (strong)
                (615, 65, 20),  # C-Cl stretch
            ],
            "PS": [
                (3060, 70, 18),  # Aromatic C-H
                (3026, 75, 18),  # Aromatic C-H
                (2920, 60, 20),  # CH2 stretch
                (1601, 80, 20),  # Aromatic C=C
                (1493, 85, 22),  # Aromatic C=C
                (1452, 75, 18),
                (756, 90, 25),  # Aromatic C-H out-of-plane
                (698, 100, 28),  # Aromatic C-H out-of-plane (strong)
            ],
            "PMMA": [
                (2995, 70, 20),  # CH3 stretch
                (2950, 65, 20),
                (1728, 100, 22),  # C=O stretch (strong)
                (1483, 50, 18),
                (1435, 48, 16),
                (1387, 45, 16),
                (1240, 75, 25),  # C-O stretch
                (1190, 80, 22),  # C-O stretch
                (1144, 85, 20),  # C-O stretch
                (986, 55, 18),
                (841, 50, 16),
                (750, 45, 15),
            ],
            "PA6": [  # Nylon 6
                (3301, 70, 30),  # N-H stretch (broad)
                (2930, 80, 22),  # CH2 stretch
                (2860, 75, 20),
                (1637, 100, 25),  # Amide I (C=O stretch)
                (1541, 85, 22),  # Amide II (N-H bend)
                (1463, 60, 18),
                (1370, 55, 16),
                (1200, 65, 20),
                (930, 50, 18),
                (690, 45, 16),
            ],
            "PC": [  # Polycarbonate
                (2968, 60, 18),
                (1768, 100, 22),  # C=O stretch (strong)
                (1598, 70, 20),  # Aromatic
                (1504, 75, 20),  # Aromatic
                (1408, 55, 18),
                (1225, 85, 25),  # C-O stretch
                (1190, 80, 22),
                (1080, 70, 20),
                (1013, 65, 18),
                (830, 60, 16),
                (701, 55, 15),
            ],
            "ABS": [
                (3060, 60, 18),  # Aromatic (from styrene)
                (3026, 62, 18),
                (2920, 75, 22),  # CH2 stretch
                (2237, 55, 15),  # C≡N stretch (from acrylonitrile)
                (1601, 70, 20),  # Aromatic
                (1493, 75, 22),
                (1452, 68, 18),
                (966, 58, 18),  # C=C stretch (from butadiene)
                (756, 80, 22),
                (698, 85, 25),
            ],
            "PU": [  # Polyurethane
                (3320, 75, 35),  # N-H stretch (broad)
                (2955, 70, 22),
                (2870, 65, 20),
                (1730, 95, 22),  # C=O stretch (ester)
                (1700, 85, 25),  # C=O stretch (urethane)
                (1535, 80, 22),  # N-H bend
                (1220, 75, 25),  # C-N stretch
                (1080, 70, 20),
                (770, 55, 18),
            ],
            "PTFE": [  # Teflon
                (1200, 100, 35),  # C-F stretch (very strong)
                (1150, 95, 30),  # C-F stretch
                (640, 75, 25),  # C-F stretch
                (555, 70, 22),
            ],
        }

        if polymer_type not in polymer_peaks:
            # Generic spectrum
            return 0.1 + 0.05 * np.random.randn(len(wavenumbers))

        # Generate spectrum based on Gaussian peaks
        for peak_center, peak_height, peak_width in polymer_peaks[polymer_type]:
            # Gaussian peak
            peak = peak_height * np.exp(
                -((wavenumbers - peak_center) ** 2) / (2 * peak_width**2)
            )
            intensities += peak

        # Add baseline and noise
        baseline = 5 + 2 * np.sin(wavenumbers / 500)
        noise = 2 * np.random.randn(len(wavenumbers))

        intensities = intensities + baseline + noise

        # Normalize to 0-1 range
        intensities = (intensities - intensities.min()) / (
            intensities.max() - intensities.min()
        )

        return intensities

    @staticmethod
    def create_comprehensive_database():
        """Create comprehensive polymer database"""

        # Common wavenumber range for FTIR (4 cm-1 resolution)
        wavenumbers = np.arange(400, 4001, 4)

        polymers_info = {
            "HDPE": {
                "name": "High-Density Polyethylene",
                "cas": "9002-88-4",
                "density": "0.941-0.965 g/cm³",
                "applications": "Bottles, pipes, containers",
                "grades": ["injection_molding", "blow_molding", "film", "pipe"],
            },
            "LDPE": {
                "name": "Low-Density Polyethylene",
                "cas": "9002-88-4",
                "density": "0.910-0.940 g/cm³",
                "applications": "Films, bags, packaging",
                "grades": ["film", "coating", "injection_molding"],
            },
            "PP": {
                "name": "Polypropylene",
                "cas": "9003-07-0",
                "density": "0.895-0.920 g/cm³",
                "applications": "Automotive, packaging, textiles",
                "grades": [
                    "homopolymer",
                    "copolymer",
                    "random_copolymer",
                    "impact_copolymer",
                ],
            },
            "PET": {
                "name": "Polyethylene Terephthalate",
                "cas": "25038-59-9",
                "density": "1.38-1.41 g/cm³",
                "applications": "Bottles, fibers, films",
                "grades": ["bottle_grade", "fiber_grade", "film_grade"],
            },
            "PVC": {
                "name": "Polyvinyl Chloride",
                "cas": "9002-86-2",
                "density": "1.30-1.58 g/cm³",
                "applications": "Pipes, windows, flooring",
                "grades": ["rigid", "flexible", "plastisol"],
            },
            "PS": {
                "name": "Polystyrene",
                "cas": "9003-53-6",
                "density": "1.04-1.065 g/cm³",
                "applications": "Packaging, insulation, disposables",
                "grades": ["general_purpose", "high_impact", "expandable"],
            },
            "PMMA": {
                "name": "Polymethyl Methacrylate (Acrylic)",
                "cas": "9011-14-7",
                "density": "1.17-1.20 g/cm³",
                "applications": "Optical, displays, glazing",
                "grades": ["extrusion", "molding", "cast"],
            },
            "PA6": {
                "name": "Polyamide 6 (Nylon 6)",
                "cas": "25038-54-4",
                "density": "1.12-1.14 g/cm³",
                "applications": "Fibers, engineering plastics",
                "grades": ["textile", "engineering", "film"],
            },
            "PC": {
                "name": "Polycarbonate",
                "cas": "25037-45-0",
                "density": "1.20-1.22 g/cm³",
                "applications": "Optical discs, safety equipment",
                "grades": ["optical", "general", "flame_retardant"],
            },
            "ABS": {
                "name": "Acrylonitrile Butadiene Styrene",
                "cas": "9003-56-9",
                "density": "1.03-1.07 g/cm³",
                "applications": "Automotive, electronics, toys",
                "grades": ["general", "high_heat", "flame_retardant"],
            },
            "PU": {
                "name": "Polyurethane",
                "cas": "9009-54-5",
                "density": "1.05-1.25 g/cm³",
                "applications": "Foams, coatings, adhesives",
                "grades": ["flexible_foam", "rigid_foam", "elastomer", "coating"],
            },
            "PTFE": {
                "name": "Polytetrafluoroethylene (Teflon)",
                "cas": "9002-84-0",
                "density": "2.13-2.20 g/cm³",
                "applications": "Non-stick coatings, seals",
                "grades": ["molding", "dispersion", "granular"],
            },
        }

        database = {
            "name": "Comprehensive Polymer Library",
            "description": "Complete FTIR reference library for common polymers",
            "version": "1.0.0",
            "created": "2025-10-16",
            "source": "SpectraGenius Pro - Synthetic Database",
            "technique": "FTIR",
            "wavenumber_range": [400, 4000],
            "resolution": 4,
            "common_wavenumbers": wavenumbers.tolist(),
            "spectra": [],
        }

        spectrum_id = 1

        for polymer_code, info in polymers_info.items():
            # Create multiple samples per polymer (different grades/conditions)
            for grade in info["grades"]:
                # Generate 3 samples per grade
                for sample_num in range(1, 4):
                    intensities = PolymerDatabaseCreator.create_realistic_ftir_spectrum(
                        polymer_code, wavenumbers
                    )

                    spectrum_entry = {
                        "id": f"{polymer_code}_{grade.upper()}_{sample_num:03d}",
                        "polymer": polymer_code,
                        "polymer_name": info["name"],
                        "technique": "FTIR",
                        "wavenumbers": wavenumbers.tolist(),
                        "intensities": intensities.tolist(),
                        "metadata": {
                            "cas_number": info["cas"],
                            "density": info["density"],
                            "grade": grade,
                            "sample_number": sample_num,
                            "applications": info["applications"],
                            "manufacturer": "Reference",
                            "acquisition_date": "2025-10-16",
                            "resolution": "4 cm⁻¹",
                            "temperature": "25°C",
                            "preparation": "KBr pellet",
                        },
                    }

                    database["spectra"].append(spectrum_entry)
                    spectrum_id += 1

                    print(
                        f"✅ Created spectrum {spectrum_id-1}: {spectrum_entry['id']}"
                    )

        return database


def main():
    """Main execution"""
    print("=" * 70)
    print("  Creating Comprehensive Polymer Database")
    print("=" * 70)
    print()

    # Create database
    creator = PolymerDatabaseCreator()
    database = creator.create_comprehensive_database()

    # Save to file
    output_path = Path("databases/comprehensive_polymer_library.json")
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w") as f:
        json.dump(database, f, indent=2)

    print()
    print("=" * 70)
    print(f"✅ Database created successfully!")
    print(f"📊 Total spectra: {len(database['spectra'])}")
    print(
        f"🧪 Polymers included: {len(set(s['polymer'] for s in database['spectra']))}"
    )
    print(f"📁 Saved to: {output_path}")
    print("=" * 70)

    # Print summary
    print("\n📋 Polymer Summary:")
    polymer_counts = {}
    for spectrum in database["spectra"]:
        polymer = spectrum["polymer"]
        polymer_counts[polymer] = polymer_counts.get(polymer, 0) + 1

    for polymer, count in sorted(polymer_counts.items()):
        print(f"   {polymer}: {count} spectra")


if __name__ == "__main__":
    main()
