from pathlib import Path
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("repository-helper")


@mcp.tool()
def get_repository_overview() -> dict:
    """Return basic information about the current study repository."""

    root = Path(__file__).resolve().parent.parent

    directories = sorted(
        path.name
        for path in root.iterdir()
        if path.is_dir() and not path.name.startswith(".")
        and path.name != ".venv"
    )

    return {
        "repository": root.name,
        "purpose": "AI and software engineering laboratory assignments",
        "main_directories": directories,
        "readme_exists": (root / "README.md").exists(),
        "agents_instructions_exist": (root / "AGENTS.md").exists(),
    }

if __name__ == "__main__":
    mcp.run(transport="stdio")