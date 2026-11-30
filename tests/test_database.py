"""
Tests for database models
"""
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models.database import Base
from models.schemas import (
    SourcingRequestModel,
    SupplierModel,
    SupplierOfferModel,
    SupplierEvaluationModel,
    RFQDraftModel,
    SourcingStatus,
    SupplierType
)


@pytest.fixture
def test_db():
    """Create a test database"""
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(bind=engine)
    TestSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    db = TestSessionLocal()
    yield db
    db.close()


def test_create_sourcing_request(test_db):
    """Test creating a sourcing request"""
    request = SourcingRequestModel(
        product_name="USB Cable",
        product_description="High quality USB-C cable",
        quantity=5000,
        currency="USD",
        status=SourcingStatus.PENDING
    )
    
    test_db.add(request)
    test_db.commit()
    test_db.refresh(request)
    
    assert request.id is not None
    assert request.product_name == "USB Cable"
    assert request.status == SourcingStatus.PENDING


def test_create_supplier(test_db):
    """Test creating a supplier"""
    # First create a sourcing request
    request = SourcingRequestModel(
        product_name="Test Product",
        product_description="Test description",
        quantity=100
    )
    test_db.add(request)
    test_db.commit()
    
    # Create supplier
    supplier = SupplierModel(
        sourcing_request_id=request.id,
        company_name="Test Supplier Co.",
        website="https://testsupplier.com",
        country="China",
        supplier_type=SupplierType.MANUFACTURER
    )
    
    test_db.add(supplier)
    test_db.commit()
    test_db.refresh(supplier)
    
    assert supplier.id is not None
    assert supplier.company_name == "Test Supplier Co."
    assert supplier.supplier_type == SupplierType.MANUFACTURER


def test_supplier_relationships(test_db):
    """Test supplier relationships with offers and evaluations"""
    # Create sourcing request
    request = SourcingRequestModel(
        product_name="Test Product",
        product_description="Test description",
        quantity=100
    )
    test_db.add(request)
    test_db.commit()
    
    # Create supplier
    supplier = SupplierModel(
        sourcing_request_id=request.id,
        company_name="Test Supplier",
        country="USA"
    )
    test_db.add(supplier)
    test_db.commit()
    
    # Create offer
    offer = SupplierOfferModel(
        supplier_id=supplier.id,
        unit_price=2.50,
        moq=1000,
        lead_time_days=30
    )
    test_db.add(offer)
    
    # Create evaluation
    evaluation = SupplierEvaluationModel(
        supplier_id=supplier.id,
        price_score=85.0,
        quality_score=90.0,
        delivery_score=75.0,
        moq_score=80.0,
        reliability_score=85.0,
        geography_score=70.0,
        total_score=82.5
    )
    test_db.add(evaluation)
    test_db.commit()
    
    # Verify relationships
    test_db.refresh(supplier)
    assert supplier.offers is not None
    assert supplier.evaluation is not None
    assert supplier.offers.unit_price == 2.50
    assert supplier.evaluation.total_score == 82.5
