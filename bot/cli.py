import click
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from dotenv import load_dotenv

from bot.client import get_binance_client
from bot.orders import place_order
from bot.validators import validate_symbol, validate_positive_float
from bot.logging_config import logger

console = Console()

@click.command()
@click.option('--symbol', required=True, prompt=True, callback=validate_symbol, help='Trading pair symbol (e.g., BTCUSDT)')
@click.option('--side', required=True, prompt=True, type=click.Choice(['BUY', 'SELL'], case_sensitive=False), help='Order side: BUY or SELL')
@click.option('--order-type', required=True, prompt="Order Type", type=click.Choice(['MARKET', 'LIMIT', 'STOP_MARKET'], case_sensitive=False), help='Order type: MARKET, LIMIT, STOP_MARKET')
@click.option('--quantity', required=True, prompt=True, type=float, callback=validate_positive_float, help='Order quantity')
@click.option('--price', type=float, callback=validate_positive_float, help='Price (required for LIMIT and STOP_MARKET)')
def place_order_cli(symbol, side, order_type, quantity, price):
    """
    Places an order on the Binance Futures Testnet.
    """
    # Load environment variables from .env file
    load_dotenv()
    
    order_type = order_type.upper()
    side = side.upper()
    
    if order_type in ['LIMIT', 'STOP_MARKET'] and price is None:
        price = click.prompt(f"Please enter the {'price' if order_type == 'LIMIT' else 'stop price'}", type=float)
        if price <= 0:
            console.print("[bold red]Price must be greater than 0.[/bold red]")
            return

    console.print(Panel.fit(
        f"[bold cyan]Order Request Summary[/bold cyan]\n"
        f"Symbol:   [bold]{symbol}[/bold]\n"
        f"Side:     [bold]{side}[/bold]\n"
        f"Type:     [bold]{order_type}[/bold]\n"
        f"Quantity: [bold]{quantity}[/bold]\n"
        + (f"Price:    [bold]{price}[/bold]" if price else ""),
        title="Preparing Order", border_style="cyan"
    ))

    try:
        with console.status("[bold green]Connecting to Binance Testnet...") as status:
            client = get_binance_client()
            
            status.update("[bold green]Placing order...")
            response = place_order(client, symbol, side, order_type, quantity, price)
        
        # Display success and table
        console.print("\n[bold green]\[SUCCESS] Order Placed Successfully![/bold green]")
        
        table = Table(show_header=True, header_style="bold magenta")
        table.add_column("Property", style="dim", width=15)
        table.add_column("Value")
        
        table.add_row("Order ID", str(response.get('orderId')))
        table.add_row("Symbol", response.get('symbol'))
        table.add_row("Status", response.get('status'))
        table.add_row("Executed Qty", response.get('executedQty', '0'))
        if 'avgPrice' in response and response['avgPrice']:
            table.add_row("Avg Price", response.get('avgPrice'))
            
        console.print(table)
        
    except Exception as e:
        console.print(f"\n[bold red]\[ERROR] Failed to place order:[/bold red] {str(e)}")

if __name__ == '__main__':
    place_order_cli()
