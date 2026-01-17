#!/bin/bash

source .venv/bin/activate
ollama serve &
python main.py