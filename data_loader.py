# ==========================================
# SECTION 1: Imports and CSV Loading
# ==========================================

import csv
import math

with open("HerShield.csv", "r") as file:
    data_obj = csv.DictReader(file)
    data = list(data_obj)
    