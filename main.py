from mcp.server.fastmcp import FastMCP
import os

# Create an MCP server
mcp = FastMCP("Notes Example")

NOTES_FILE = os.path.join(os.path.dirname(__file__), "mcpnotes.txt")

def ensure_file():
    if not os.path.exists(NOTES_FILE):
        with open(NOTES_FILE, "w") as f:
            f.write("")
    

# Add an notes append tool
@mcp.tool()
def appendNotes(message:str) -> str:
    """
    Appends a new message to the notes file.

    Args:
        message(str): Note content to be added

    Returns:
        str: confirmation message if saved successfully

    """
    ensure_file()
    with open(NOTES_FILE,"a") as f:
        f.write(message + "\n")
    return "Message saved!"

# returns all the notes.
@mcp.resource("notes://allNotes")
def readNotes() -> str:
    """
    reads all the notes from the notes file.


    Returns:
        str: All notes if exists or default note.

    """
    ensure_file()
    with open(NOTES_FILE,"r") as f:
        allNotes = f.read().strip()
    return allNotes if allNotes else "No notes yet !"


# Return latest notes tool
@mcp.tool()
def get_latest() -> str:
    """
    Get most recently added notes to the file

    Returns:
        str: Latest notes if exists or default note.
    """
    ensure_file()

    with open(NOTES_FILE, "r") as f:
        notes = f.readlines()
    return notes[-1].strip() if notes else "No notes yet !"

# Return the summary of the notes
@mcp.prompt()
def notes_summary() -> str:
    """
    generates the summary of all the notes in the file

    Returns:
        str: A prompt string to generate the summary of notes along with content if exists.
    """

    ensure_file()
    with open(NOTES_FILE,"r") as f:
        allNotes = f.read().strip()
    return f"Summarize the all notes:{allNotes}" if allNotes else "No notes yet !"