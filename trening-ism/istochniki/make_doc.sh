#!/bin/sh
# Сценарий: scenarij.md -> ../Сценарий_тренинга_ИСМ.docx (оформление берётся из исходного docx)
cd "$(dirname "$0")" && pandoc scenarij.md -f markdown -t docx --reference-doc=scenarij_ishodnyi.docx -o "../Сценарий_тренинга_ИСМ.docx" && echo "Готово: ../Сценарий_тренинга_ИСМ.docx"
