
import os
from pathlib import Path
from typing import Optional
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field, field_validator


class Settings(BaseSettings):
    """Application settings loaded from environment variables"""
    
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore"
    )
    

    anthropic_api_key: str = Field(..., description="Anthropic Claude API key")
    anthropic_model: str = Field(
        default="claude-3-5-sonnet-20241022",
        description="Claude model to use"
    )
    tavily_api_key: str = Field(..., description="Tavily Search API key")
    firecrawl_api_key: Optional[str] = Field(None, description="Firecrawl API key")
    

    database_url: str = Field(
        default="sqlite:///./supplier_sourcing.db",
        description="Database connection URL"
    )
    

    app_name: str = Field(default="Supplier Sourcing AI")
    company_name: str = Field(default="Your Company")
    company_email: str = Field(default="contact@yourcompany.com")
    company_country: str = Field(default="Your Country")
    default_currency: str = Field(default="USD")
    

    max_search_attempts: int = Field(default=3, ge=1, le=10)
    max_suppliers_to_discover: int = Field(default=20, ge=5, le=100)
    min_suppliers_to_evaluate: int = Field(default=5, ge=1, le=50)
    timeout_seconds: int = Field(default=300, ge=60, le=3600)
    

    weight_price: int = Field(default=25, ge=0, le=100)
    weight_quality: int = Field(default=25, ge=0, le=100)
    weight_delivery: int = Field(default=15, ge=0, le=100)
    weight_moq: int = Field(default=10, ge=0, le=100)
    weight_reliability: int = Field(default=15, ge=0, le=100)
    weight_geography: int = Field(default=10, ge=0, le=100)
    

    log_level: str = Field(default="INFO")
    log_file: str = Field(default="logs/supplier_sourcing.log")
    
    @field_validator("anthropic_model")
    @classmethod
    def validate_model(cls, v: str) -> str:
        """Validate Claude model name"""
        valid_models = [
            "claude-3-5-sonnet-20241022",
            "claude-3-5-haiku-20241022",
            "claude-3-opus-20240229",
            "claude-3-sonnet-20240229",
            "claude-3-haiku-20240307"
        ]
        if v not in valid_models:
            raise ValueError(f"Invalid model. Must be one of: {valid_models}")
        return v
    
    def validate(self) -> bool:
        """Validate critical settings"""
        # Check API keys
        if not self.anthropic_api_key or self.anthropic_api_key == "your_anthropic_api_key_here":
            print("❌ ANTHROPIC_API_KEY not configured")
            return False
        
        if not self.tavily_api_key or self.tavily_api_key == "your_tavily_api_key_here":
            print("❌ TAVILY_API_KEY not configured")
            return False
        
        
        total_weight = (
            self.weight_price +
            self.weight_quality +
            self.weight_delivery +
            self.weight_moq +
            self.weight_reliability +
            self.weight_geography
        )
        if total_weight != 100:
            print(f"❌ Scoring weights must sum to 100, got {total_weight}")
            return False
        
        return True
    
    def get_scoring_weights(self) -> dict[str, int]:
        """Return scoring weights as a dictionary"""
        return {
            "price": self.weight_price,
            "quality": self.weight_quality,
            "delivery": self.weight_delivery,
            "moq": self.weight_moq,
            "reliability": self.weight_reliability,
            "geography": self.weight_geography
        }
    
    @property
    def project_root(self) -> Path:
        """Get project root directory"""
        return Path(__file__).parent.parent
    
    @property
    def exports_dir(self) -> Path:
        """Get exports directory"""
        path = self.project_root / "exports"
        path.mkdir(exist_ok=True)
        return path
    
    @property
    def logs_dir(self) -> Path:
        """Get logs directory"""
        path = self.project_root / "logs"
        path.mkdir(exist_ok=True)
        return path



settings = Settings()
