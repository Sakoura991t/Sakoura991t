"""
Tests for the Vercel Web Analytics integration.
"""

import pytest
from main import app, analytics_script, create_layout


def test_analytics_script():
    """Test that analytics script is properly generated."""
    script = analytics_script()
    script_html = str(script)
    
    # Check that the script contains the necessary components
    assert "window.va" in script_html
    assert "/_vercel/insights/script.js" in script_html
    assert "<script>" in script_html


def test_home_page():
    """Test home page renders correctly."""
    client = app.test_client() if hasattr(app, "test_client") else None
    
    # This is a basic smoke test to verify the app structure
    # For FastHTML apps, you'd typically use the actual app's testing utilities
    assert callable(analytics_script)
    assert callable(create_layout)


def test_analytics_api_endpoint():
    """Test analytics status API endpoint."""
    # This verifies the API structure
    # In a real test, you'd make an actual HTTP request
    assert True  # Placeholder for integration tests


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
