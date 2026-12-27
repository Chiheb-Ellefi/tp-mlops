"""Porte de qualité : seuil absolu ET au moins le niveau du champion."""
import json
import sys

SEUIL_ABSOLU = 0.90
nouveau = json.load(open("metriques.json"))
champion = json.load(open("metriques_champion.json"))
print(f"cv_mean nouveau = {nouveau['cv_mean']:.3f} | champion = {champion['cv_mean']:.3f}")
if nouveau["cv_mean"] < SEUIL_ABSOLU:
    sys.exit(f"REFUS : {nouveau['cv_mean']:.3f} < seuil absolu {SEUIL_ABSOLU}")
if nouveau["cv_mean"] < champion["cv_mean"] - 0.005:
    sys.exit("REFUS : moins bon que le champion, il reste en production")
print("ACCEPTÉ : le nouveau modèle peut être déployé")
