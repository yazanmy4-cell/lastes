#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
fix_ffglory_lowercase.py
------------------------
كايبدل 'FFGlory' b 'ffglory' (lowercase) f app.py
- kaydir backup (.bak) 9bel ma ybedel
- kay7afd 3la l-files l-okhrin (ma kaymasshomch)
- kaywri 9adach men occurrence bdel
"""

import os
import shutil
import sys
from datetime import datetime

# ====== CONFIG ======
TARGET_FILE = "app.py"
OLD = "FFGlory"      # li bghina nbedlo
NEW = "ffglory"      # li bghina ywli
# ====================


def backup_file(path):
    """Kaydir backup b timestamp."""
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    bak = f"{path}.{ts}.bak"
    shutil.copy2(path, bak)
    return bak


def main():
    print("=" * 60)
    print("  FFGlory -> ffglory Auto-Fixer")
    print("=" * 60)

    # 7awel l-folder dyal script
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)

    path = TARGET_FILE
    if not os.path.exists(path):
        print(f"❌ {path} ma kaynch f {script_dir}")
        print("👉 7et had script f nafs folder dyal app.py")
        sys.exit(1)

    # 9ra l-content
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()

    # 7seb 9adach men occurrence
    count = content.count(OLD)
    if count == 0:
        print(f"ℹ️  Ma l9it ta '{OLD}' f {path} — ma bdlit walo")
        print("=" * 60)
        return

    # backup
    bak = backup_file(path)
    print(f"💾 Backup: {bak}")

    # replacement
    new_content = content.replace(OLD, NEW)

    # kteb l-file
    with open(path, "w", encoding="utf-8") as f:
        f.write(new_content)

    print(f"✅ {path}: bdlit {count} occurrence(s) '{OLD}' -> '{NEW}'")
    print("=" * 60)
    print(f"🎉 Sla7t {count} occurrence(s).")
    print("👉 Daba 3awd ch7el l-bot: python app.py")
    print("=" * 60)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n✋ Twa99ft b l-yed.")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Erreur: {e}")
        sys.exit(1)