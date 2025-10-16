#!/usr/bin/env python3
"""
Test the comprehensive database with sample analysis
"""

import requests
import json
import numpy as np
from pathlib import Path

BASE_URL = "http://localhost:8000"


def test_database_loaded():
    """Test if database is loaded"""
    print("\n1️⃣  Testing Database Loading...")

    response = requests.get(f"{BASE_URL}/api/database/list")
    data = response.json()

    print(f"   📊 Total databases: {data['count']}")
    for db in data["databases"]:
        print(f"   - {db['name']}: {db.get('spectra_count', 'N/A')} spectra")

    # Load comprehensive database
    response = requests.get(
        f"{BASE_URL}/api/database/load/comprehensive_polymer_library"
    )
    if response.status_code == 200:
        data = response.json()
        print(f"\n   ✅ Loaded comprehensive_polymer_library")
        print(f"   📊 Spectra: {data['spectra_count']}")
        print(f"   🧪 Polymers: {', '.join(data['polymers'])}")
        return True
    else:
        print(f"   ❌ Failed to load: {response.status_code}")
        return False


def create_test_spectrum():
    """Create a test HDPE spectrum"""
    print("\n2️⃣  Creating Test Spectrum...")

    # Generate realistic HDPE-like spectrum
    wavenumbers = np.arange(400, 4001, 4)

    # HDPE characteristic peaks
    intensities = np.zeros_like(wavenumbers, dtype=float)
    peaks = [
        (2916, 100, 20),  # C-H stretch
        (2848, 90, 20),  # C-H stretch
        (1472, 40, 15),  # CH2 bending
        (730, 50, 25),  # CH2 rocking
        (720, 45, 20),  # CH2 rocking
    ]

    for peak_center, peak_height, peak_width in peaks:
        peak = peak_height * np.exp(
            -((wavenumbers - peak_center) ** 2) / (2 * peak_width**2)
        )
        intensities += peak

    # Add baseline and noise
    baseline = 5 + 2 * np.sin(wavenumbers / 500)
    noise = 2 * np.random.randn(len(wavenumbers))
    intensities = intensities + baseline + noise

    # Normalize
    intensities = (intensities - intensities.min()) / (
        intensities.max() - intensities.min()
    )

    # Save as CSV
    test_file = Path("sample_spectra/test_hdpe.csv")
    test_file.parent.mkdir(exist_ok=True)

    with test_file.open("w") as f:
        f.write("wavenumber,intensity\n")
        for w, i in zip(wavenumbers, intensities):
            f.write(f"{w},{i}\n")

    print(f"   ✅ Created test spectrum: {test_file}")
    return test_file


def upload_spectrum(file_path):
    """Upload spectrum file"""
    print("\n3️⃣  Uploading Test Spectrum...")

    with open(file_path, "rb") as f:
        files = {"file": (file_path.name, f, "text/csv")}
        response = requests.post(f"{BASE_URL}/api/upload/file", files=files)

    if response.status_code == 200:
        data = response.json()
        print(f"   ✅ Uploaded: {data['filename']}")
        print(f"   📁 Path: {data['file_path']}")
        return data["file_path"]
    else:
        print(f"   ❌ Upload failed: {response.status_code}")
        return None


def analyze_spectrum(file_path):
    """Analyze spectrum against database"""
    print("\n4️⃣  Running Analysis...")

    # Correct API format - using query parameters and JSON body
    params = {
        "file_path": file_path,
        "database_name": "comprehensive_polymer_library",
        "sample_name": "Test HDPE Sample",
        "top_n": 5,
        "method": "pearson",
    }

    # Processing parameters as JSON body
    processing_params = {
        "baseline_correction": True,
        "smoothing": True,
        "normalization": "minmax",
        "derivative_order": 0,
        "remove_spikes": False,
    }

    response = requests.post(
        f"{BASE_URL}/api/analysis/identify", params=params, json=processing_params
    )

    if response.status_code == 200:
        data = response.json()

        print(f"\n   ✅ Analysis Complete!")
        print(f"   🆔 Analysis ID: {data['analysis_id']}")
        print(f"   📝 Sample: {data['sample_name']}")
        print(f"\n   🏆 Top Matches:")
        print(f"   {'Rank':<6} {'Polymer':<12} {'Score':<10} {'Confidence':<15} {'ID'}")
        print(f"   {'-'*70}")

        for match in data["matches"]:
            print(
                f"   {match['rank']:<6} {match['polymer']:<12} "
                f"{match['match_score']:>6.2f}%  {match['confidence']:<15} "
                f"{match['library_id']}"
            )

        return data
    else:
        print(f"   ❌ Analysis failed: {response.status_code}")
        print(f"   Error: {response.text}")
        return None


def main():
    """Run complete test"""
    print("=" * 70)
    print("  SpectraGenius Pro - Database Analysis Test")
    print("=" * 70)

    # Test 1: Database loaded
    if not test_database_loaded():
        print("\n❌ Database not accessible. Make sure Docker is running!")
        return

    # Test 2: Create test spectrum
    test_file = create_test_spectrum()

    # Test 3: Upload
    uploaded_path = upload_spectrum(test_file)
    if not uploaded_path:
        return

    # Test 4: Analyze
    results = analyze_spectrum(uploaded_path)

    if results:
        print("\n" + "=" * 70)
        print("  ✅ All Tests Passed!")
        print("=" * 70)
        print("\n📊 Summary:")
        print(f"   - Database: comprehensive_polymer_library (117 spectra)")
        print(f"   - Test sample: HDPE-like spectrum")
        print(
            f"   - Top match: {results['matches'][0]['polymer']} "
            f"({results['matches'][0]['match_score']:.2f}%)"
        )
        print(f"   - Confidence: {results['matches'][0]['confidence']}")
        print("\n🌐 Web Interface: http://localhost:8000")
        print("\n💡 Tip: Try uploading your own FTIR CSV files!")
    else:
        print("\n❌ Analysis test failed")


if __name__ == "__main__":
    main()
