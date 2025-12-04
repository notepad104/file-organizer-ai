import typer
from pathlib import Path
from rich.console import Console
from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn
from rich.prompt import Confirm
from rich.table import Table
from typing import Optional

from .ai import AIOrganizer
from .utils import get_files_in_directory, get_file_content_snippet, safe_move_file

app = typer.Typer()
console = Console()

@app.command()
def organize(
    directory: str = typer.Argument(".", help="Directory to organize"),
    dry_run: bool = typer.Option(False, "--dry-run", help="Simulate without moving files"),
    yes: bool = typer.Option(False, "--yes", "-y", help="Skip confirmation")
):
    """
    Organize files in a directory using AI.
    """
    target_dir = Path(directory).resolve()
    if not target_dir.exists():
        console.print(f"[red]Directory not found: {target_dir}[/red]")
        raise typer.Exit(1)

    # 1. Scan files
    files = get_files_in_directory(target_dir)
    if not files:
        console.print("[yellow]No files found to organize.[/yellow]")
        raise typer.Exit()

    console.print(f"[bold blue]Found {len(files)} files in {target_dir}[/bold blue]")

    try:
        organizer = AIOrganizer()
    except Exception as e:
        console.print(f"[red]Error initializing AI: {e}[/red]")
        console.print("Please check your AWS credentials.")
        raise typer.Exit(1)

    # 2. Global Planning
    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        transient=True,
    ) as progress:
        progress.add_task(description="Planning organization structure...", total=None)
        initial_plan = organizer.plan_organization(files)

    # 3. Content Verification & Final Plan
    final_moves = []
    
    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        BarColumn(),
        TextColumn("[progress.percentage]{task.percentage:>3.0f}%"),
    ) as progress:
        task = progress.add_task("Verifying file contents...", total=len(files))
        
        for filename in files:
            proposed_folder = initial_plan.get(filename, "Unsorted")
            file_path = target_dir / filename
            
            # Get content snippet for verification
            content = get_file_content_snippet(file_path)
            
            # Verify with AI
            final_folder = organizer.verify_content(filename, proposed_folder, content)
            final_moves.append((filename, final_folder))
            
            progress.advance(task)

    # 4. Review Plan
    table = Table(title="Proposed Organization")
    table.add_column("File", style="cyan")
    table.add_column("Destination", style="green")
    
    for filename, folder in final_moves:
        table.add_row(filename, folder)
        
    console.print(table)
    
    if dry_run:
        console.print("[yellow]Dry run completed. No files moved.[/yellow]")
        return

    if not yes and not Confirm.ask("Proceed with these moves?"):
        console.print("[red]Operation cancelled.[/red]")
        raise typer.Exit()

    # 5. Execute Moves
    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        BarColumn(),
        TextColumn("[progress.percentage]{task.percentage:>3.0f}%"),
    ) as progress:
        task = progress.add_task("Moving files...", total=len(final_moves))
        
        for filename, folder in final_moves:
            src = target_dir / filename
            dest = target_dir / folder
            
            safe_move_file(src, dest)
            progress.advance(task)

    console.print("[bold green]Organization complete![/bold green]")

def main():
    app()

if __name__ == "__main__":
    main()
