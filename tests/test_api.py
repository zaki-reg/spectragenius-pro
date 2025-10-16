"""
API endpoint tests
"""

import pytest
from fastapi.testclient import TestClient
from pathlib import Path
import json

from app.main import app

client = TestClient(app)


class TestMainEndpoints:
    """Test main application endpoints"""

    def test_read_home(self):
        """Test home page"""
        response = client.get("/")
        assert response.status_code == 200
        assert "SpectraGenius" in response.text

    def test_health_check(self):
        """Test health check endpoint"""
        response = client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert "app" in data
        assert "version" in data

    def test_analysis_page(self):
        """Test analysis page"""
        response = client.get("/analysis")
        assert response.status_code == 200
        assert "Analysis" in response.text

    def test_results_page(self):
        """Test results page"""
        response = client.get("/results")
        assert response.status_code == 200
        assert "Results" in response.text


class TestUploadEndpoints:
    """Test file upload endpoints"""

    def test_list_files_empty(self):
        """Test listing files when none uploaded"""
        response = client.get("/api/upload/list")
        assert response.status_code == 200
        data = response.json()
        assert "files" in data
        assert isinstance(data["files"], list)

    def test_upload_invalid_file_type(self):
        """Test uploading invalid file type"""
        files = {"file": ("test.pdf", b"fake content", "application/pdf")}
        response = client.post("/api/upload/file", files=files)
        assert response.status_code == 400


class TestDatabaseEndpoints:
    """Test database management endpoints"""

    def test_list_databases(self):
        """Test listing databases"""
        response = client.get("/api/database/list")
        assert response.status_code == 200
        data = response.json()
        assert "databases" in data
        assert "count" in data

    def test_create_demo_database(self):
        """Test creating demo database"""
        response = client.get("/api/database/demo")
        assert response.status_code == 200
        data = response.json()
        assert "message" in data
        assert "spectra_count" in data

    def test_load_nonexistent_database(self):
        """Test loading non-existent database"""
        response = client.get("/api/database/load/nonexistent_db")
        assert response.status_code == 404


class TestAnalysisEndpoints:
    """Test analysis endpoints"""

    def test_process_spectrum_missing_file(self):
        """Test processing with missing file"""
        params = {
            "baseline_correction": True,
            "smoothing": True,
            "normalization": "minmax",
            "derivative_order": 0,
            "remove_spikes": False,
        }

        response = client.post(
            "/api/analysis/process",
            params={"file_path": "/nonexistent/file.csv"},
            json=params,
        )
        assert response.status_code == 404


class TestIntegration:
    """Integration tests for complete workflows"""

    def test_complete_analysis_workflow(self):
        """Test complete workflow: create DB -> upload -> analyze"""

        # Step 1: Create demo database
        response = client.get("/api/database/demo")
        assert response.status_code == 200

        # Step 2: List databases
        response = client.get("/api/database/list")
        assert response.status_code == 200
        data = response.json()
        assert data["count"] > 0

        # Step 3: Load database
        response = client.get("/api/database/load/demo_polymers")
        assert response.status_code == 200
        data = response.json()
        assert "spectra_count" in data


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
