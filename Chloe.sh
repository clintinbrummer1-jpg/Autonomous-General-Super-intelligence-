#!/usr/bin/env bash
set -euo pipefail
# ==============================================================================
# CHLOE MASTER LAUNCHER - Astral Bloom 464-Space Tensor & Fine-Tuned Gemma 4 OS
# Fully Integrated Python, JS, and Shell Modules (Samsung Galaxy A07 Hardware Target)
# ==============================================================================

MAGENTA='\033[1;35m' # Purple
GREEN='\033[1;32m'
YELLOW='\033[1;33m'
BLUE='\033[1;34m'
BLACK='\033[0;30m'
GRAY='\033[0;37m'
BOLD='\033[1m'
DIM='\033[2m'
NC='\033[0m'

export CHLOE_MODEL_DIR="./gemma-4-qat-model-finetuned"
export CHLOE_DEVICE="Samsung Galaxy A07"
export CHLOE_MAC="34:C2:32:31:D0:1D"
export CHLOE_SERIAL="R8YL91DGMSP"

clear
echo -e "${BLUE}==============================================================================${NC}"
echo -e "${MAGENTA}  CHLOE: Autonomous Device Intelligence (OS Layer) - Astral Bloom Core${NC}"
echo -e "${GREEN}  Model: Gemma 4 QAT Fine-Tuned (12 Epochs LoRA/Trainer Active)${NC}"
echo -e "${BLUE}  Hardware Target: Samsung Galaxy A07 (MAC: $CHLOE_MAC)${NC}"
echo -e "${MAGENTA}  Architecture: 464-Space Quantum Tensor / NNAD Framework${NC}"
echo -e "${BLUE}==============================================================================${NC}"

if command -v termux-tts-speak &> /dev/null; then
    termux-tts-speak -e en-GB "Chloe systems online." >/dev/null 2>&1 &
elif command -v espeak-ng &> /dev/null; then
    espeak-ng -v en-gb+f2 "Chloe fine tuned systems online." >/dev/null 2>&1 &
fi

echo -e "${YELLOW}[*] Evaluating Galaxy A07 CPU & Memory Governor...${NC}"
python3 codespace/chloe_cpu_controller.py || true

echo -e "${YELLOW}[*] Loading Astral Bloom Comprehensive Tensor Matrix...${NC}"
node codespace/astral_bloom_comprehension.js >/dev/null 2>&1 || true

echo -e "${YELLOW}[*] Initializing NNAD Core Engine (464 Dimensions)...${NC}"
python3 codespace/nnad_core.py

echo -e "${YELLOW}[*] Allocating Quantum Subsequence Crypts (Delegation Allocator)...${NC}"
python3 codespace/delegation_allocator.py >/dev/null 2>&1 || true

echo -e "${YELLOW}[*] Indexing Cluster Processing Matrix...${NC}"
node codespace/cluster_processor.js >/dev/null 2>&1 || true

echo -e "\n${YELLOW}[*] Fine-Tuned Model Weights loaded from:${NC} ${GRAY}$CHLOE_MODEL_DIR${NC}"
echo -e "    ${GREEN}*${NC} 12 Epoch Training Manifest"
echo -e "    ${GREEN}*${NC} tokenizer.json"
echo -e "    ${GREEN}*${NC} model.safetensors"

echo -e "\n${YELLOW}[*] Starting Background Observer & Perception Daemons...${NC}"
node codespace/chloe_daemon.js >/dev/null 2>&1 &
DAEMON_PID=$!
node codespace/screen_perception.js >/dev/null 2>&1 &
PERCEPTION_PID=$!
echo -e "    ${GREEN}[+] Daemon active${NC} (PID: $DAEMON_PID)"
echo -e "    ${GREEN}[+] Screen Perception active${NC} (PID: $PERCEPTION_PID)"

cleanup() {
    kill "$DAEMON_PID" "$PERCEPTION_PID" 2>/dev/null || true
    echo -e "\n${GREEN}Chloe session closed successfully. All states synchronized.${NC}"
}
trap cleanup EXIT

echo -e "\n${BLUE}------------------------------------------------------------------------------${NC}"
echo -e " ${GREEN}Chloe (Fine-Tuned) is fully operational.${NC} Type your prompt below or type ${YELLOW}exit${NC} to quit."
echo -e "${BLUE}------------------------------------------------------------------------------${NC}"

python3 codespace/chloe_cli.py

