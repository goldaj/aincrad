"""E05991 — Maison-atelier de bougeoirs à plateau double rebord ; invention non canonique, recette métier v58."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v58 import construire_candidat,run
ROW={'origin': 'E05991', 'entrance_id': '105991', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+04_+09', 'plan_x': '-1631.260000000', 'plan_z': '2693.060000000', 'game_x': '1202.739990234', 'game_y': '0.750000000', 'game_z': '2475.060058594', 'angle_rad': '0.662177879', 'sx': '1.279444463', 'sy': '0.996085823', 'sz': '1.141379293', 'threshold_x': '1199.146973877', 'threshold_z': '2479.668849792', 'outward_x': '-0.614835904', 'outward_z': '0.788655065', 'shell_width': '21.289955859', 'shell_depth': '11.687723963', 'ground_storey_height': '3.814012615', 'upper_storey_height': '3.097826908', 'storeys': '2', 'door_width': '2.891544486', 'door_height': '2.731267326', 'door_local_x': '0.000000000', 'door_local_z': '5.843861981', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=129
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
