# -*- coding: utf-8 -*-
"""看外审那一格现在记了什么。"""
import os
import sys

sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run"))
from 共用.册 import 存储  # noqa: E402

con = 存储.开()
row = con.execute("SELECT text FROM segments WHERE anchor = ?", ("ac000005-039",)).fetchone()
print(row[0].strip())
