#!/bin/bash
# Get absolute path of the project folder
cd "$(dirname "$0")" || exit 1
SCRIPT_DIR="$(pwd)"

# Remove the Launch Agent if already running
if launchctl print gui/$(id -u)/com.cozy-link-normalizer > /dev/null 2>&1; then
    launchctl bootout gui/$(id -u)/com.cozy-link-normalizer || exit 1
fi

# Create a new virtual environment
python3 -m venv --clear .venv || exit 1
# Make the shell script executable
chmod +x run.sh || exit 1
# Create necessary folders if they do not exist
mkdir -p ~/Library/LaunchAgents/ || exit 1
mkdir -p ~/Library/Logs/ || exit 1
PLIST_PATH="$HOME/Library/LaunchAgents/com.cozy-link-normalizer.plist"

# Create the PLIST for the Launch Agent
cat > "$PLIST_PATH" <<EOF || exit 1
<?xml version="1.0" encoding="UTF-8" ?>

<plist version="1.0">
    <dict>
        <key>Label</key>
        <string>com.cozy-link-normalizer</string>

        <key>StartInterval</key>
        <integer>3600</integer>

        <key>RunAtLoad</key>
        <true/>

        <key>ProgramArguments</key>
        <array>
            <string>$SCRIPT_DIR/run.sh</string>
        </array>

        <key>StandardErrorPath</key>
        <string>$HOME/Library/Logs/cozy-link-normalizer-error.log</string>
    </dict>
</plist>
EOF

# Check if the PLIST is valid
plutil -lint "$PLIST_PATH" > /dev/null || exit 1

# Load the Launch Agent
launchctl bootstrap gui/$(id -u) "$PLIST_PATH" || exit 1

echo "Successfully installed Cozy Link Normalizer"

