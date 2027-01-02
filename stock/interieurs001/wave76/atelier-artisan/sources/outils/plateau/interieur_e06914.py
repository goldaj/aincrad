"""E06914 — Maison-atelier de coupes à pied triangulaire et bordure basse ; invention non canonique, recette métier v76."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v76 import construire_candidat,run
ROW={'origin': 'E06914', 'entrance_id': '106914', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+14_+10', 'plan_x': '852.150000000', 'plan_z': '2847.320000000', 'game_x': '3686.149902344', 'game_y': '0.560000002', 'game_z': '2629.320068359', 'angle_rad': '2.628116799', 'sx': '1.060555536', 'sy': '1.029759407', 'sz': '0.825000009', 'threshold_x': '3684.075040436', 'threshold_z': '2625.640785217', 'outward_x': '-0.491207825', 'outward_z': '-0.871042406', 'shell_width': '17.647644121', 'shell_depth': '8.448000089', 'ground_storey_height': '3.697866031', 'upper_storey_height': '3.202551756', 'storeys': '3', 'door_width': '2.396855512', 'door_height': '2.823600294', 'door_local_x': '0.000000000', 'door_local_z': '4.224000045', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=115
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
