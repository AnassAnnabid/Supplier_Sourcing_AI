"""
Supplier Sourcing AI - Main Entry Point
Agentic AI application for automated supplier sourcing
"""
import sys
from pathlib import Path


sys.path.insert(0, str(Path(__file__).parent))

from cli.menu import main_menu
from config.settings import settings
from models.database import init_database


def main():
    """Main application entry point"""
    print("\n" + "="*60)
    print("  🚀 Supplier Sourcing AI")
    print("  Intelligent Supplier Discovery & Evaluation Platform")
    print("="*60 + "\n")
    

    init_database()
    

    if not settings.validate():
        print("❌ Configuration error. Please check your .env file.")
        return
    
    main_menu()


if __name__ == "__main__":
    main()
