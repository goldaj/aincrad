"""E08920 — Maison-atelier de plateaux avec coupe et morceau de pain ovale ; invention non canonique, recette métier v68."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v68 import construire_candidat,run
ROW={'origin': 'E08920', 'entrance_id': '108920', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+18_+11', 'plan_x': '1874.640000000', 'plan_z': '3195.870000000', 'game_x': '4708.640136719', 'game_y': '0.128519997', 'game_z': '2977.870117188', 'angle_rad': '-2.705958486', 'sx': '1.248333305', 'sy': '1.090371847', 'sz': '1.064655152', 'threshold_x': '4710.940393829', 'threshold_z': '2972.928195190', 'outward_x': '0.421985424', 'outward_z': '-0.906602615', 'shell_width': '20.772266199', 'shell_depth': '10.902068758', 'ground_storey_height': '3.915525303', 'upper_storey_height': '3.391056445', 'storeys': '3', 'door_width': '2.821233270', 'door_height': '2.989799605', 'door_local_x': '0.000000000', 'door_local_z': '5.451034379', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=313
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
