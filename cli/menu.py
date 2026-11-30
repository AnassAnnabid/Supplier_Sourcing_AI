"""
Main menu and navigation
"""
import questionary
from rich.console import Console
from rich.panel import Panel

console = Console()


def main_menu():
    """Display main menu and handle user selection"""
    
    while True:
        console.print()
        console.print(Panel.fit(
            "[bold cyan]Main Menu[/bold cyan]\n\n"
            "What would you like to do?",
            border_style="cyan"
        ))
        
        choice = questionary.select(
            "Select an option:",
            choices=[
                "🚀 Start a new sourcing request",
                "📋 View previous sourcing requests",
                "🏢 View supplier database",
                "⚙️  Settings",
                "❌ Exit"
            ],
            style=questionary.Style([
                ('selected', 'fg:cyan bold'),
                ('pointer', 'fg:cyan bold'),
            ])
        ).ask()
        
        if choice is None or "Exit" in choice:
            console.print("\n[yellow]Goodbye! 👋[/yellow]\n")
            break
        elif "new sourcing" in choice:
            handle_new_sourcing_request()
        elif "previous sourcing" in choice:
            handle_view_previous_requests()
        elif "supplier database" in choice:
            handle_view_supplier_database()
        elif "Settings" in choice:
            handle_settings()


def handle_new_sourcing_request():
    """Handle new sourcing request flow"""
    console.print("\n[yellow]📝 New Sourcing Request[/yellow]")
    console.print("[dim]This feature will be implemented in Phase 8[/dim]\n")
    
    input("Press Enter to return to main menu...")


def handle_view_previous_requests():
    """Handle viewing previous requests"""
    console.print("\n[yellow]📋 Previous Sourcing Requests[/yellow]")
    console.print("[dim]This feature will be implemented in Phase 8[/dim]\n")
    
    input("Press Enter to return to main menu...")


def handle_view_supplier_database():
    """Handle viewing supplier database"""
    console.print("\n[yellow]🏢 Supplier Database[/yellow]")
    console.print("[dim]This feature will be implemented in Phase 8[/dim]\n")
    
    input("Press Enter to return to main menu...")


def handle_settings():
    """Handle settings view"""
    from config.settings import settings
    
    console.print("\n[yellow]⚙️  Application Settings[/yellow]\n")
    
    console.print(f"[cyan]Company:[/cyan] {settings.company_name}")
    console.print(f"[cyan]Model:[/cyan] {settings.anthropic_model}")
    console.print(f"[cyan]Max Suppliers:[/cyan] {settings.max_suppliers_to_discover}")
    console.print(f"[cyan]Database:[/cyan] {settings.database_url}")
    
    console.print("\n[cyan]Scoring Weights:[/cyan]")
    weights = settings.get_scoring_weights()
    for criterion, weight in weights.items():
        console.print(f"  • {criterion.capitalize()}: {weight}%")
    
    console.print("\n[dim]Edit .env file to change settings[/dim]\n")
    
    input("Press Enter to return to main menu...")
