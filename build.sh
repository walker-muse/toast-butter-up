#!/usr/bin/env bash
set -euo pipefail
python3 toast_model.py
pdflatex -interaction=nonstopmode toast_butter_up.tex
pdflatex -interaction=nonstopmode toast_butter_up.tex
