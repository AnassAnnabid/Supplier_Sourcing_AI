"""
Tests for configuration management
"""
import pytest
from config.settings import Settings


def test_settings_validation():
    """Test settings validation"""
    # Test invalid model name
    with pytest.raises(ValueError):
        Settings(
            anthropic_api_key="test",
            anthropic_model="invalid-model",
            tavily_api_key="test"
        )


def test_scoring_weights_sum():
    """Test that scoring weights must sum to 100"""
    settings = Settings(
        anthropic_api_key="test",
        tavily_api_key="test",
        weight_price=30,
        weight_quality=30,
        weight_delivery=20,
        weight_moq=10,
        weight_reliability=5,
        weight_geography=5
    )
    
    weights = settings.get_scoring_weights()
    total = sum(weights.values())
    assert total == 100, f"Weights must sum to 100, got {total}"


def test_currency_validation():
    """Test currency code validation"""
    from models.schemas import ProductRequirements
    
    # Valid currency
    req = ProductRequirements(
        product_name="Test Product",
        product_description="A test product description",
        quantity=100,
        currency="USD"
    )
    assert req.currency == "USD"
    
    # Invalid currency should raise error
    with pytest.raises(ValueError):
        ProductRequirements(
            product_name="Test Product",
            product_description="A test product description",
            quantity=100,
            currency="INVALID"
        )


def test_product_requirements_validation():
    """Test product requirements schema validation"""
    from models.schemas import ProductRequirements
    
    # Valid requirements
    req = ProductRequirements(
        product_name="USB Cable",
        product_description="High quality USB-C cable for fast charging",
        quantity=5000,
        target_unit_price=1.50,
        currency="USD"
    )
    
    assert req.product_name == "USB Cable"
    assert req.quantity == 5000
    
    # Invalid quantity
    with pytest.raises(ValueError):
        ProductRequirements(
            product_name="Test",
            product_description="Description",
            quantity=0  # Must be > 0
        )
