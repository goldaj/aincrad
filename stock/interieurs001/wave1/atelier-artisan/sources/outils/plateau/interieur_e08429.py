"""E08429 — Cartes des collines ; invention non canonique, recette métier v1."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v1 import construire_candidat,run
ROW={'origin': 'E08429', 'entrance_id': '108429', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+05_+11', 'plan_x': '-1464.930000000', 'plan_z': '3119.010000000', 'game_x': '1369.069946289', 'game_y': '0.219999999', 'game_z': '2901.010009766', 'angle_rad': '0.123220247', 'sx': '0.905000008', 'sy': '0.984472334', 'sz': '1.138793127', 'threshold_x': '1368.353312454', 'threshold_z': '2906.796422729', 'outward_x': '-0.122908671', 'outward_z': '0.992417986', 'shell_width': '15.059200125', 'shell_depth': '11.661241622', 'ground_storey_height': '3.535240153', 'upper_storey_height': '3.061708960', 'storeys': '3', 'door_width': '2.045300017', 'door_height': '2.699423141', 'door_local_x': '0.000000000', 'door_local_z': '5.830620811', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=307
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
