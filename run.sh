#!/bin/bash
# Get absolute path of the project folder
cd "$(dirname "$0")" || exit 1
SCRIPT_DIR="$(pwd)"

# Define paths to Python and the script itself
PYTHON_PATH="$SCRIPT_DIR/.venv/bin/python"
SCRIPT_PATH="$SCRIPT_DIR/cozy_link_normalizer.py"

# Run script
"$PYTHON_PATH" "$SCRIPT_PATH"

EXIT_CODE=$?

# Send a message if the script failed
if [ "$EXIT_CODE" -ne 0 ]; then
    osascript -e 'display notification "Error: Cozy Link Normalizer failed.\nPlease run the script manually to investigate." with title "Cozy Link Normalizer"'
    echo "Error: Cozy Link Normalizer failed."
fi

exit "$EXIT_CODE"

