"""E07507 — Maison-atelier de préparation des pots de fleurs à deux feuilles latérales ; invention non canonique, recette métier v37."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v37 import construire_candidat,run
ROW={'origin': 'E07507', 'entrance_id': '107507', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+03_+10', 'plan_x': '-2007.840000000', 'plan_z': '2950.160000000', 'game_x': '826.159973145', 'game_y': '0.429999977', 'game_z': '2732.159912109', 'angle_rad': '3.085393051', 'sx': '0.949444441', 'sy': '1.058059692', 'sz': '0.931896548', 'threshold_x': '825.891968536', 'threshold_z': '2727.396134644', 'outward_x': '-0.056170024', 'outward_z': '-0.998421218', 'shell_width': '15.798755506', 'shell_depth': '9.542620649', 'ground_storey_height': '3.799492355', 'upper_storey_height': '3.290565643', 'storeys': '3', 'door_width': '2.145744438', 'door_height': '2.901199677', 'door_local_x': '0.000000000', 'door_local_z': '4.771310325', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=214
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
