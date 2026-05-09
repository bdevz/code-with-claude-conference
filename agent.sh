#!/bin/bash
# ──────────────────────────────────────────────────────────────────────
# Code with Claude SF 2026 — Conference Summary Agent
#
# Downloads transcripts and generates HTML summary pages for the
# "Code with Claude" conference (San Francisco, May 6, 2026).
#
# Usage:
#   ./agent.sh                  # Generate HTML from recap data
#   ./agent.sh --with-whisper   # Also try Whisper transcription
#   ./agent.sh --open           # Generate and open in browser
#   ./agent.sh --regenerate     # Force regenerate HTML pages
# ──────────────────────────────────────────────────────────────────────

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$SCRIPT_DIR"

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m'

echo -e "${BLUE}╔══════════════════════════════════════════════════════════════╗${NC}"
echo -e "${BLUE}║  Code with Claude SF 2026 — Conference Summary Agent       ║${NC}"
echo -e "${BLUE}╚══════════════════════════════════════════════════════════════╝${NC}"
echo ""

# Parse arguments
WITH_WHISPER=false
OPEN_BROWSER=false
REGENERATE=false

for arg in "$@"; do
    case $arg in
        --with-whisper) WITH_WHISPER=true ;;
        --open) OPEN_BROWSER=true ;;
        --regenerate) REGENERATE=true ;;
        --help)
            echo "Usage: ./agent.sh [OPTIONS]"
            echo ""
            echo "Options:"
            echo "  --with-whisper   Download audio and transcribe with Whisper"
            echo "  --open           Open HTML in browser after generation"
            echo "  --regenerate     Force regenerate all HTML pages"
            echo "  --help           Show this help"
            exit 0
            ;;
    esac
done

# Step 1: Download transcripts
echo -e "${YELLOW}Step 1: Downloading transcripts...${NC}"
if [ "$WITH_WHISPER" = true ]; then
    python3 scripts/download_transcripts.py --whisper --model base
else
    python3 scripts/download_transcripts.py
fi
echo ""

# Step 2: Generate HTML pages
echo -e "${YELLOW}Step 2: Generating HTML summary pages...${NC}"
if [ "$REGENERATE" = true ]; then
    rm -f html-summaries/*.html
fi
python3 scripts/generate_html.py --from-transcripts
echo ""

# Step 3: Summary
echo -e "${GREEN}╔══════════════════════════════════════════════════════════════╗${NC}"
echo -e "${GREEN}║  Done!                                                      ║${NC}"
echo -e "${GREEN}╚══════════════════════════════════════════════════════════════╝${NC}"
echo ""
echo "Project structure:"
echo "  code-with-claude-conference/"
echo "  ├── scripts/"
echo "  │   ├── download_transcripts.py   # Transcript downloader"
echo "  │   └── generate_html.py          # HTML page generator"
echo "  ├── transcripts/                  # Downloaded transcripts"
echo "  ├── html-summaries/               # Generated HTML pages"
echo "  │   ├── index.html                # Main overview page"
echo "  │   └── NN-session-name.html      # Individual session pages"
echo "  └── agent.sh                      # This script"
echo ""

HTML_COUNT=$(ls -1 html-summaries/*.html 2>/dev/null | wc -l | tr -d ' ')
echo -e "Generated ${GREEN}${HTML_COUNT}${NC} HTML files"
echo -e "Open: ${BLUE}file://$(pwd)/html-summaries/index.html${NC}"

# Open if requested
if [ "$OPEN_BROWSER" = true ]; then
    echo ""
    echo "Opening in browser..."
    open html-summaries/index.html
fi
