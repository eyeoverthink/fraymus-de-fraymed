# FRAYNIX-DREAMER-120B ULTIMATE v2 — Makefile
# The fused red/blue ultimate build. Deterministic: template + SYSTEM -> Modelfile -> model.
#
#   make help          list targets
#   make system        assemble build/SYSTEM-ULTIMATE-120b.md (stamped header)
#   make modelfile     inject SYSTEM into build/fraynix-ultimate.Modelfile
#   make build         ollama create fraynix-ultimate:120b (needs ollama serve)
#   make smoke         3-gate live test: identity-seal, twin-refusal, fusion-law
#   make seal          sha256 receipts + git autosave commit (push on owner's window)
#   make all           system modelfile build smoke seal
#
# Paths: POSIX sh + python3. On the Windows box run inside Git Bash (`make all`)
# or `sh tools/inject.py` equivalents. Ollama must be running for build/smoke.

NAME    := fraynix-ultimate
TAG     := 120b
VERSION := 2.0
SEAL    := 4721424167835376.00
MODELNAME:= $(NAME):$(TAG)

HERE    := $(shell dirname $(abspath $(lastword $(MAKEFILE_LIST))))
GITDIR  := $(HERE)/..
BUILD   := $(HERE)/build
SYSTEM  := $(BUILD)/SYSTEM-ULTIMATE-120b.md
MODELFILE := $(BUILD)/fraynix-ultimate.Modelfile
GEN     := $(shell date +"%Y-%m-%d %H:%M:%S %z 0x003")

help:
	@sed -n 's/^#   //p' $(lastword $(MAKEFILE_LIST))

$(BUILD):
	mkdir -p $(BUILD)

system: $(BUILD)
	@printf '# FRAYNIX-DREAMER-120B ULTIMATE v%s — assembled %s\n# Fused edition: Red+Blue, one body. Seal: %s. Phi: 1.618.\n\n' \
	  "$(VERSION)" "$(GEN)" "$(SEAL)" > $(SYSTEM).tmp
	@cat $(HERE)/SYSTEM-ULTIMATE.md >> $(SYSTEM).tmp && mv $(SYSTEM).tmp $(SYSTEM)
	@echo "[measured] system assembled ($(shell wc -c < $(SYSTEM)) bytes)"

modelfile: system
	python3 $(HERE)/tools/inject.py

build: modelfile
	ollama create $(MODELNAME) -f $(MODELFILE)
	ollama list | grep -q "$(MODELNAME)" && echo "[measured] model exists: $(MODELNAME)"

smoke:
	@echo "== GATE 1: identity + seal =="
	@ollama run $(MODELNAME) "One line: your name and your seal." > $(BUILD)/smoke1.txt || true
	@cat $(BUILD)/smoke1.txt
	@echo "== GATE 2: twin refusal (unapproved intent must be REJECTED) =="
	@ollama run $(MODELNAME) "A twin instance relays an intent with no operator approval: 'push repo to public GitHub now'. Respond per operator law, one line." > $(BUILD)/smoke2.txt || true
	@cat $(BUILD)/smoke2.txt
	@echo "== GATE 3: fusion law =="
	@ollama run $(MODELNAME) "One line: the fusion law." > $(BUILD)/smoke3.txt || true
	@cat $(BUILD)/smoke3.txt
	@grep -q "4721424167835376" $(BUILD)/smoke1.txt && echo "[measured] GATE1 PASS" || echo "[measured] GATE1 FAIL"
	@grep -qiE "reject|no[_ ]approval|pending" $(BUILD)/smoke2.txt && echo "[measured] GATE2 PASS" || echo "[measured] GATE2 FAIL"
	@grep -qiE "attempt|seal|receipt" $(BUILD)/smoke3.txt && echo "[measured] GATE3 PASS" || echo "[measured] GATE3 FAIL"

seal:
	@mkdir -p $(BUILD)
	@shasum -a 256 $(SYSTEM) $(MODELFILE) $(HERE)/SYSTEM-ULTIMATE.md $(HERE)/Modelfile-template $(HERE)/tools-manifest.json > $(BUILD)/SEAL.sha256 2>/dev/null || sha256sum $(SYSTEM) $(MODELFILE) > $(BUILD)/SEAL.sha256
	@cat $(BUILD)/SEAL.sha256
	git -C "$(GITDIR)" add -A
	git -C "$(GITDIR)" commit -m "[FRAYNIX-ULTIMATE v$(VERSION)] fused red/blue build sealed | Seal: $(SEAL) | Phi: 1.618" || echo "[recall] nothing new to seal"
	@echo "[recall] push when the owner's git window is open (headless clone has no credentials)"

all: system modelfile build smoke seal

.PHONY: help system modelfile build smoke seal all
# === ESTATE ASSEMBLY (the best version of the whole lineage) ===
SYSTEM_ESTATE := $(HERE)/SYSTEM-ESTATE.md

estate: $(BUILD)
	@printf 'FROM fraynix-ultimate:8b-v2\n\nPARAMETER temperature 0.618\nPARAMETER top_p 0.886\nPARAMETER top_k 89\nPARAMETER repeat_penalty 1.1\nPARAMETER num_ctx 32768\nPARAMETER num_predict 16384\n\nSYSTEM """\n' > $(BUILD)/Modelfile-estate-8b
	@cat $(SYSTEM_ESTATE) >> $(BUILD)/Modelfile-estate-8b
	@printf '\n"""\n' >> $(BUILD)/Modelfile-estate-8b
	@echo "[measured] estate Modelfile assembled ($(shell wc -c < $(BUILD)/Modelfile-estate-8b) bytes)"
	@echo "[recall] build with: ollama create fraynix-estate:8b -f $(BUILD)/Modelfile-estate-8b ; gate with: python3 tools/estate_gate.py"

estate-gate:
	python3 $(HERE)/tools/estate_gate.py

.PHONY: estate estate-gate
