#!/bin/bash
# Define paths to Launch Agent file and log
PLIST_PATH="$HOME/Library/LaunchAgents/com.cozy-link-normalizer.plist"
LOG_PATH="$HOME/Library/Logs/cozy-link-normalizer-error.log"

# Remove the Launch Agent if it is loaded
if launchctl print gui/$(id -u)/com.cozy-link-normalizer > /dev/null 2>&1; then
    launchctl bootout gui/$(id -u)/com.cozy-link-normalizer || exit 1
fi

# Remove the installed PLIST and error log
rm -f "$PLIST_PATH" || exit 1
rm -f "$LOG_PATH" || exit 1

echo "Successfully removed Cozy Link Normalizer"