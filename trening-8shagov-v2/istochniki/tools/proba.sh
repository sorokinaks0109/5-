#!/bin/bash
# сборка пробы: снимки 3D-контейнера -> файл с упражнениями
cd "$(dirname "$0")/.." && NODE_PATH=$(npm root -g) node tools/snimki3d.cjs && python3 -B make_deck.py proba
