import json
from pathlib import Path

def test_report_exists():
    """The agent produced a report file."""
    assert Path('/app/report.json').exists(), 'no report.json found'

def test_report_schema_and_values():
    """The report file contains the correct keys and values."""
    content = Path('/app/report.json').read_text()
    data = json.loads(content)
    
    assert 'total_requests' in data
    assert 'unique_ips' in data
    assert 'top_path' in data
    
    assert data['total_requests'] == 6
    assert data['unique_ips'] == 3
    assert data['top_path'] == '/index.html'
