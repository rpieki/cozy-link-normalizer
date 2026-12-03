import json
import logging
import pathlib
import shutil
import subprocess
import sys
import re
import tempfile
import urllib.parse

# Define logging parameters
log_path = pathlib.Path(__file__).parent / "cozy_link_normalizer.log"
logging_list = [logging.FileHandler(filename=log_path, mode="a", encoding="utf-8"), logging.StreamHandler()]
logging.basicConfig(level=logging.INFO, 
                    format="%(asctime)s | %(levelname)s | %(message)s", 
                    datefmt="%Y-%m-%d %H:%M",
                    handlers=logging_list)


## Define journal folder; starting by checking if a saved configuration already exists
config_path = pathlib.Path(__file__).parent / "config.json"
if config_path.is_file():
    config = json.loads(config_path.read_text(encoding="utf-8"))
else:
    config = {}
    
journal_path = config.get("journal_path")

if journal_path:
    journal_path = pathlib.Path(journal_path)
    
# Choose a new journal folder if none exists or if the existing one is faulty
if not journal_path or not journal_path.is_dir():
    result = subprocess.run(["osascript", "-e", 'POSIX path of (choose folder with prompt "Please select your Cozy journal folder.")'],
                            capture_output=True, text=True)

    if result.returncode:
        sys.exit(result.stderr)
        
    result_path = result.stdout.rstrip("\n") 
    journal_path = pathlib.Path(result_path)
    
    if not journal_path.is_dir():
        sys.exit("Not a valid folder.")
    
    # Save journal path to config
    config["journal_path"] = result_path
    json_config = json.dumps(config)
    config_path.write_text(json_config, encoding="utf-8")
    logging.info(f"New Cozy journal folder successfully saved: \n\t{journal_path}")


## Change the absolute Cozy attachment links to relative Markdown paths
journal_entries = journal_path.glob("*.md")

for entry_path in journal_entries:
    # Find all cozy attachment links within Markdown files
    entry_content = entry_path.read_text(encoding="utf-8")
    original_content = entry_content
    # Extract Cozy links based on file extensions
    cozy_links = re.findall(r"cozy-file://.*?\.[a-zA-Z0-9]{1,5}(?=\))", entry_content)
    converted_links = []
    
    # Change the absolute Cozy attachment links to relative Markdown paths
    for cozy_link in cozy_links:
        # Extract the absolute attachment path from a Cozy link
        absolute_path = cozy_link.removeprefix("cozy-file://")
        absolute_path = pathlib.Path(urllib.parse.unquote(absolute_path))
        
        if not absolute_path.is_file():
            logging.warning(f"Extracted attachment path is not a valid file: \n\t{absolute_path}")
            continue
        
        entry_parent_path = entry_path.parent
        # Check if the attachment is within the journal folder
        try:
            relative_path = absolute_path.relative_to(entry_parent_path)
        except ValueError:
            logging.warning(f"Extracted attachment path is outside the Journal folder: \n\t{absolute_path}")
            continue

        relative_path = urllib.parse.quote(str(relative_path))
        
        entry_content = entry_content.replace(cozy_link, relative_path)
        converted_links.append((cozy_link, relative_path))
        
    # Replace the original file atomically using a temporary file
    if entry_content != original_content:
        temporary_path = None
        
        # Write the changed entry content to the temporary file
        try:
            with tempfile.NamedTemporaryFile(dir=entry_parent_path, 
                                            mode="w", 
                                            delete=False, 
                                            encoding="utf-8", 
                                            suffix=".tmp") as temporary_entry:
                temporary_path = pathlib.Path(temporary_entry.name)
                temporary_entry.write(entry_content)

            # Keep the original file permissions
            shutil.copymode(entry_path, temporary_path)
            
            # Check if the content has changed during execution
            entry_content_check = entry_path.read_text(encoding="utf-8")
            if entry_content_check != original_content:
                logging.warning(f"Content of {entry_path.name} changed during execution. Conversion for this file aborted.")
                continue
            
            temporary_path.replace(entry_path)
            logging.info(f"{entry_path.name} fixed. Converted Cozy links successfully to relative Markdown paths: \n\t{converted_links}")

        # Remove the temporary file if it still exists
        finally:
            if temporary_path:
                temporary_path.unlink(missing_ok=True)

