"""
Basic tests for JARVIS backend
"""

import pytest


def test_app_imports():
    """Test that the main app can be imported"""
    from app.server import app
    assert app is not None


def test_config_loads():
    """Test that config loads successfully"""
    from app.core.config import settings
    assert settings.APP_NAME == "JARVIS"


def test_models_import():
    """Test that all models can be imported"""
    from app.models import User, Profile, Job, Resume, Application, Referral, Email
    assert User is not None
    assert Profile is not None
    assert Job is not None
    assert Resume is not None
    assert Application is not None
    assert Referral is not None
    assert Email is not None


def test_jwt_round_trip():
    """Access tokens are signed with a non-placeholder secret and decode back"""
    from app.core.config import settings
    from app.core.security import create_access_token, decode_token
    assert settings.JWT_SECRET != "your-super-secret-jwt-key-change-in-production"
    token = create_access_token({"sub": "42"})
    payload = decode_token(token)
    assert payload["sub"] == "42" and payload["type"] == "access"


def test_tampered_token_rejected():
    from fastapi import HTTPException
    from app.core.security import create_access_token, decode_token
    token = create_access_token({"sub": "42"})
    with pytest.raises(HTTPException):
        decode_token(token[:-2] + ("AA" if not token.endswith("AA") else "BB"))
