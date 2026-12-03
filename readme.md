# Cozy Link Normalizer

Cozy Link Normalizer is a small Python tool that improves the compatibility of Cozy journals with other Markdown editors.  
[Cozy](https://cozyjournal.app/) is a local Markdown-based journaling app but internally uses special Cozy links instead of relative Markdown paths for attachments. Fortunately, it supports relative Markdown paths out of the box. You might prefer relative Markdown paths in general or you might want to view these entries in other Markdown editors/viewers like Obsidian. Cozy Link Normalizer fixes this by changing internal Cozy links to relative Markdown paths.

*If you encounter any issues or have suggestions for improvements, feel free to open an issue on GitHub.*

**Example: Absolute Cozy attachment link -> Path relative to the Markdown file**

`![](cozy-file:///Users/example/Journal/attachments/image.jpeg)`

becomes

`![](attachments/image.jpeg)`


### Requirements
- macOS (only tested on macOS 15 Sequoia)
- Python (tested with Python 3.15, uses only the Python standard library)


### Usage
There are two ways to run the script: on-demand or automatic execution. For either, open a terminal and navigate to the project folder first.  

#### **1. Manual execution**  
Run the script on demand with the following command:
```
python3 cozy_link_normalizer.py
```

#### **2. Automatic execution**  
Run the script automatically every hour. 

**Installation**
Make the script executable and run the installation script, which loads the macOS Launch Agent, which handles the automatic execution:
```
chmod +x ./install.sh
./install.sh
```
- Put the project folder in the user's home folder (e.g. `~/Scripts/`), outside protected folders such as Documents or Desktop. Otherwise the launch agent does not have the necessary permissions.
- The script runs on login and every hour, as well as immediately after installation. You can change the interval but you have to do that before installation by changing the `install.sh` script.

**Uninstallation**
Make the script executable and run the uninstallation script, which unloads the Launch Agent and removes its PLIST and error log:
```
chmod +x ./uninstall.sh
./uninstall.sh
```
- Does not remove the project folder, `config.json` or the conversion log. It also does not modify the journal folder or revert any changes.
- Before moving the project folder to the Trash, run the uninstallation script if you used automatic execution. Otherwise, you have to manually unload the Launch Agent and remove its PLIST and error log.

#### **3. First execution and configuration**
- During the first execution, regardless of the execution method, you are asked to choose a folder. Make sure to choose a Cozy journal folder that you use in the Cozy app itself.
- The chosen journal path will be saved in `config.json` for subsequent executions. To change the journal path, edit `config.json` or delete it and run the script again.
- Successful conversions, warnings and changes to the journal path are saved to `cozy_link_normalizer.log` to keep track of the changes.
- Unsuccessful automatic execution of the Python script triggers a macOS notification and error details can be found in `~/Library/Logs/cozy-link-normalizer-error.log`.


### Safety and limitations
- Before using the script, you should back up your journal manually. The script has no undo functionality (only logging) and no automatic backups.
- The script checks for simultaneous changes to journal entries to reduce the risk of data loss, but a small risk remains.
- Supports only one Cozy journal.
- Unusual directory paths and file extensions can cause problems with link extraction or Launch Agent execution.
- Not all file metadata is preserved, such as macOS tags, extended attributes (xattr) or modification and creation dates. Cozy stores the creation date independently by storing the journal's date in the YAML header.

