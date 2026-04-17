#!/bin/bash

# Script to clone recommended repositories
# Run with: chmod +x download_scripts.sh && ./download_scripts.sh

echo "Downloading Cronus Zen Scripts..."

# Call of Duty
echo "Downloading COD-Pro..."
git clone https://github.com/Fadexz/COD-Pro.git CallOfDuty/Sources/COD-Pro

echo "Downloading Zen Scripts..."
git clone https://github.com/Sahr03/Zen_Scripts.git CallOfDuty/Sources/Zen_Scripts

# Create sources directory for other games
mkdir -p ApexLegends/Sources
mkdir -p Fortnite/Sources
mkdir -p Warzone/Sources
mkdir -p GTAV/Sources
mkdir -p Roblox/Sources

echo "Done! Scripts saved to respective game folders."
echo "Open in Zen Studio to compile and upload."
