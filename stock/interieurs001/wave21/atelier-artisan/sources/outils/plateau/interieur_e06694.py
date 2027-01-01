"""E06694 — Maison-atelier de décoration des jarres domestiques ; invention non canonique, recette métier v21."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v21 import construire_candidat,run
ROW={'origin': 'E06694', 'entrance_id': '106694', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+06_+10', 'plan_x': '-1246.580000000', 'plan_z': '2809.800000000', 'game_x': '1587.420043945', 'game_y': '0.610000014', 'game_z': '2591.800048828', 'angle_rad': '2.720968308', 'sx': '0.696111130', 'sy': '0.978221297', 'sz': '0.854310346', 'threshold_x': '1585.633978424', 'threshold_z': '2587.807249146', 'outward_x': '-0.408330456', 'outward_z': '-0.912834179', 'shell_width': '11.583289195', 'shell_depth': '8.748137939', 'ground_storey_height': '3.655612988', 'upper_storey_height': '3.042268234', 'storeys': '3', 'door_width': '1.573211153', 'door_height': '2.682282797', 'door_local_x': '0.000000000', 'door_local_z': '4.374068970', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=89
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
