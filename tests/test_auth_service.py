"""Tests for AuthenticationService class."""

import pytest
from src.data_processor import AuthenticationService


def test_authentication_success():
    """Test successful authentication."""
    auth = AuthenticationService(username="admin", password="12345")
    assert auth.authenticate("admin", "12345") is True


def test_authentication_wrong_username():
    """Test authentication with wrong username."""
    auth = AuthenticationService(username="admin", password="12345")
    assert auth.authenticate("wronguser", "12345") is False


def test_authentication_wrong_password():
    """Test authentication with wrong password."""
    auth = AuthenticationService(username="admin", password="12345")
    assert auth.authenticate("admin", "wrongpass") is False


def test_authentication_wrong_both():
    """Test authentication with both wrong credentials."""
    auth = AuthenticationService(username="admin", password="12345")
    assert auth.authenticate("wronguser", "wrongpass") is False


def test_authentication_with_default_credentials():
    """Test using default credentials from config."""
    auth = AuthenticationService()
    # Will use config defaults (admin/12345)
    result = auth.authenticate("admin", "12345")
    assert result is True
