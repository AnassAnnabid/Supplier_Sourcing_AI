"""
Pydantic schemas and SQLAlchemy models
"""
from datetime import datetime
from typing import Optional, List, Dict, Any
from enum import Enum
from pydantic import BaseModel, Field, field_validator
from sqlalchemy import Column, Integer, String, Float, DateTime, Text, JSON, ForeignKey, Enum as SQLEnum
from sqlalchemy.orm import relationship
from models.database import Base



class SourcingStatus(str, Enum):
    """Status of sourcing request"""
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    FAILED = "failed"


class SupplierType(str, Enum):
    """Type of supplier"""
    MANUFACTURER = "manufacturer"
    WHOLESALER = "wholesaler"
    DISTRIBUTOR = "distributor"
    TRADER = "trader"
    UNKNOWN = "unknown"



class ProductRequirements(BaseModel):
    """Product requirements schema"""
    product_name: str = Field(..., min_length=1, max_length=200)
    product_description: str = Field(..., min_length=10)
    quantity: int = Field(..., gt=0)
    target_unit_price: Optional[float] = Field(None, gt=0)
    total_budget: Optional[float] = Field(None, gt=0)
    currency: str = Field(default="USD", max_length=3)
    specifications: Optional[Dict[str, Any]] = Field(default_factory=dict)
    preferred_countries: Optional[List[str]] = Field(default_factory=list)
    destination_country: str = Field(default="Your Country")
    max_delivery_days: Optional[int] = Field(None, gt=0)
    additional_requirements: Optional[str] = None
    
    @field_validator("currency")
    @classmethod
    def validate_currency(cls, v: str) -> str:
        """Validate currency code"""
        valid_currencies = ["USD", "EUR", "GBP", "CNY", "JPY", "MAD"]
        if v.upper() not in valid_currencies:
            raise ValueError(f"Currency must be one of: {valid_currencies}")
        return v.upper()


class SupplierInfo(BaseModel):
    """Supplier information schema"""
    company_name: str
    website: Optional[str] = None
    country: Optional[str] = None
    city: Optional[str] = None
    contact_email: Optional[str] = None
    phone: Optional[str] = None
    supplier_type: SupplierType = SupplierType.UNKNOWN
    product_catalog: Optional[List[str]] = Field(default_factory=list)
    certifications: Optional[List[str]] = Field(default_factory=list)
    source_url: Optional[str] = None


class SupplierOffer(BaseModel):
    """Supplier offer schema"""
    supplier_id: int
    unit_price: Optional[float] = None
    moq: Optional[int] = None
    lead_time_days: Optional[int] = None
    shipping_options: Optional[List[str]] = Field(default_factory=list)
    payment_terms: Optional[str] = None
    warranty: Optional[str] = None
    bulk_pricing: Optional[Dict[str, float]] = Field(default_factory=dict)


class SupplierEvaluation(BaseModel):
    """Supplier evaluation schema"""
    supplier_id: int
    price_score: float = Field(..., ge=0, le=100)
    quality_score: float = Field(..., ge=0, le=100)
    delivery_score: float = Field(..., ge=0, le=100)
    moq_score: float = Field(..., ge=0, le=100)
    reliability_score: float = Field(..., ge=0, le=100)
    geography_score: float = Field(..., ge=0, le=100)
    total_score: float = Field(..., ge=0, le=100)
    strengths: List[str] = Field(default_factory=list)
    weaknesses: List[str] = Field(default_factory=list)
    risks: List[str] = Field(default_factory=list)
    missing_info: List[str] = Field(default_factory=list)
    recommendation: str


class RFQDraft(BaseModel):
    """RFQ draft schema"""
    supplier_id: int
    subject: str
    body: str
    recipient_email: Optional[str] = None



    """Sourcing request database model"""
    __tablename__ = "sourcing_requests"
    
    id = Column(Integer, primary_key=True, index=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    status = Column(SQLEnum(SourcingStatus), default=SourcingStatus.PENDING)
    
    # Product information
    product_name = Column(String(200), nullable=False)
    product_description = Column(Text, nullable=False)
    quantity = Column(Integer, nullable=False)
    target_unit_price = Column(Float, nullable=True)
    total_budget = Column(Float, nullable=True)
    currency = Column(String(3), default="USD")
    specifications = Column(JSON, nullable=True)
    
    # Requirements
    preferred_countries = Column(JSON, nullable=True)
    destination_country = Column(String(100), default="Your Country")
    max_delivery_days = Column(Integer, nullable=True)
    additional_requirements = Column(Text, nullable=True)
    
    # Results
    suppliers_discovered = Column(Integer, default=0)
    suppliers_evaluated = Column(Integer, default=0)
    best_supplier_id = Column(Integer, nullable=True)
    
    # Relationships
    suppliers = relationship("SupplierModel", back_populates="sourcing_request")
    rfq_drafts = relationship("RFQDraftModel", back_populates="sourcing_request")


class SupplierModel(Base):
    """Supplier database model"""
    __tablename__ = "suppliers"
    
    id = Column(Integer, primary_key=True, index=True)
    sourcing_request_id = Column(Integer, ForeignKey("sourcing_requests.id"))
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Basic information
    company_name = Column(String(200), nullable=False, index=True)
    website = Column(String(500), nullable=True)
    country = Column(String(100), nullable=True, index=True)
    city = Column(String(100), nullable=True)
    supplier_type = Column(SQLEnum(SupplierType), default=SupplierType.UNKNOWN)
    
    # Contact information
    contact_email = Column(String(200), nullable=True)
    phone = Column(String(50), nullable=True)
    
    # Product information
    product_catalog = Column(JSON, nullable=True)
    certifications = Column(JSON, nullable=True)
    
    # Metadata
    source_url = Column(String(500), nullable=True)
    discovery_method = Column(String(100), nullable=True)
    
    # Relationships
    sourcing_request = relationship("SourcingRequestModel", back_populates="suppliers")
    offers = relationship("SupplierOfferModel", back_populates="supplier", uselist=False)
    evaluation = relationship("SupplierEvaluationModel", back_populates="supplier", uselist=False)
    rfq_draft = relationship("RFQDraftModel", back_populates="supplier", uselist=False)


class SupplierOfferModel(Base):
    """Supplier offer database model"""
    __tablename__ = "supplier_offers"
    
    id = Column(Integer, primary_key=True, index=True)
    supplier_id = Column(Integer, ForeignKey("suppliers.id"), unique=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Pricing
    unit_price = Column(Float, nullable=True)
    moq = Column(Integer, nullable=True)
    bulk_pricing = Column(JSON, nullable=True)
    
    # Delivery
    lead_time_days = Column(Integer, nullable=True)
    shipping_options = Column(JSON, nullable=True)
    
    # Terms
    payment_terms = Column(String(200), nullable=True)
    warranty = Column(String(200), nullable=True)
    
    # Relationships
    supplier = relationship("SupplierModel", back_populates="offers")


class SupplierEvaluationModel(Base):
    """Supplier evaluation database model"""
    __tablename__ = "supplier_evaluations"
    
    id = Column(Integer, primary_key=True, index=True)
    supplier_id = Column(Integer, ForeignKey("suppliers.id"), unique=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Scores
    price_score = Column(Float, nullable=False)
    quality_score = Column(Float, nullable=False)
    delivery_score = Column(Float, nullable=False)
    moq_score = Column(Float, nullable=False)
    reliability_score = Column(Float, nullable=False)
    geography_score = Column(Float, nullable=False)
    total_score = Column(Float, nullable=False, index=True)
    
    # Analysis
    strengths = Column(JSON, nullable=True)
    weaknesses = Column(JSON, nullable=True)
    risks = Column(JSON, nullable=True)
    missing_info = Column(JSON, nullable=True)
    recommendation = Column(Text, nullable=True)
    
    # Relationships
    supplier = relationship("SupplierModel", back_populates="evaluation")


class RFQDraftModel(Base):
    """RFQ draft database model"""
    __tablename__ = "rfq_drafts"
    
    id = Column(Integer, primary_key=True, index=True)
    sourcing_request_id = Column(Integer, ForeignKey("sourcing_requests.id"))
    supplier_id = Column(Integer, ForeignKey("suppliers.id"), unique=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Email content
    subject = Column(String(300), nullable=False)
    body = Column(Text, nullable=False)
    recipient_email = Column(String(200), nullable=True)
    
    # Status
    is_sent = Column(Integer, default=0)  # Using Integer as boolean for SQLite
    sent_at = Column(DateTime, nullable=True)
    
    # Relationships
    sourcing_request = relationship("SourcingRequestModel", back_populates="rfq_drafts")
    supplier = relationship("SupplierModel", back_populates="rfq_draft")
