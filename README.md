# LoRA-Tuned AI Task Assistant

A personalized AI assistant fine-tuned with LoRA for specific writing tasks.

## Features

- ✅ Fine-tune on your writing style
- ✅ Lightweight (RTX 3050 compatible)
- ✅ Fast training (minutes, not hours)
- ✅ Easy to iterate and improve
- ✅ Preference-based feedback system

## System Requirements

- GPU: NVIDIA RTX 3050 (6GB) or similar
- RAM: 8GB+
- Storage: 50GB free
- Python: 3.9+

## Quick Start

1. Create virtual environment: `python -m venv venv`
2. Activate: `venv\Scripts\activate` (Windows)
3. Install: `pip install -r requirements.txt`
4. Prepare data: Add examples to `data/training/`
5. Run: `python scripts/01_prepare_data.py`
6. Train: `python scripts/02_train_lora.py`
7. Infer: `python scripts/03_inference.py`

## Project Structure

