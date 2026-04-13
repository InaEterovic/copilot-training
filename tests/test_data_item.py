"""Tests for DataItem class."""

import pytest
from src.data_processor import DataItem


def test_data_item_creation():
    """Test creating a DataItem."""
    item = DataItem(id=1, value="Test", timestamp="2026-04-13 12:00:00")
    assert item.id == 1
    assert item.value == "Test"
    assert item.timestamp == "2026-04-13 12:00:00"


def test_data_item_to_dict():
    """Test converting DataItem to dictionary."""
    item = DataItem(id=1, value="Test", timestamp="2026-04-13 12:00:00")
    data = item.to_dict()
    
    assert data["id"] == 1
    assert data["value"] == "Test"
    assert data["timestamp"] == "2026-04-13 12:00:00"


def test_data_item_from_dict():
    """Test creating DataItem from dictionary."""
    data = {"id": 1, "value": "Test", "timestamp": "2026-04-13 12:00:00"}
    item = DataItem.from_dict(data)
    
    assert item.id == 1
    assert item.value == "Test"
    assert item.timestamp == "2026-04-13 12:00:00"


def test_data_item_roundtrip():
    """Test DataItem to_dict and from_dict roundtrip."""
    original = DataItem(id=1, value="Test", timestamp="2026-04-13 12:00:00")
    data = original.to_dict()
    restored = DataItem.from_dict(data)
    
    assert original == restored
