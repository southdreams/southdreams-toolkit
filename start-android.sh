#!/data/data/com.termux/files/usr/bin/bash
# ====================================================
#   SOUTHDREAMS TOOLKIT — Android Launcher
# ====================================================

clear
echo ""
echo "===================================================="
echo "  SOUTHDREAMS TOOLKIT"
echo "  by SouthDreams | Dirty Road Creations"
echo "===================================================="
echo ""

# Install Python if needed
if ! command -v python3 &> /dev/null; then
    echo "  Installing Python..."
    pkg update -y && pkg install python -y
fi

# Install Pillow if needed
python3 -c "from PIL import Image" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "  Installing Pillow..."
    pip install Pillow --quiet
fi

# Try to launch GUI (works if Termux:X11 is installed)
python3 -c "import tkinter" 2>/dev/null
if [ $? -eq 0 ]; then
    echo "  Launching GUI..."
    python3 "$(dirname "$0")/src/launcher.py"
else
    # No GUI available — show terminal menu instead
    echo "  GUI not available. Running in terminal mode."
    echo ""
    echo "  What do you want to do?"
    echo ""
    echo "  1) Dirty Road Deduper — Find duplicate files"
    echo "  2) Photo Sorter       — Sort photos by date and type"
    echo ""
    read -rp "  Type 1 or 2: " CHOICE

    SCRIPT_DIR="$(dirname "$0")/src"

    if [ "$CHOICE" = "1" ]; then
        echo ""
        read -rp "  Folder to scan: " FOLDER
        echo ""
        echo "  1) Preview only   2) Delete duplicates"
        read -rp "  Type 1 or 2: " MODE
        if [ "$MODE" = "2" ]; then
            python3 "$SCRIPT_DIR/deduper.py" "$FOLDER" --confirm
        else
            python3 "$SCRIPT_DIR/deduper.py" "$FOLDER"
        fi

    elif [ "$CHOICE" = "2" ]; then
        echo ""
        read -rp "  Unsorted photos folder: " SOURCE
        read -rp "  Destination folder:     " DEST
        echo ""
        echo "  1) Preview only   2) Sort files"
        read -rp "  Type 1 or 2: " MODE
        if [ "$MODE" = "2" ]; then
            python3 "$SCRIPT_DIR/photo_sorter.py" "$SOURCE" "$DEST" --confirm
        else
            python3 "$SCRIPT_DIR/photo_sorter.py" "$SOURCE" "$DEST"
        fi
    fi
fi

echo ""
read -rp "  Press Enter to close..."
