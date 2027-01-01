"""E09759 — Maison-atelier de maquettes de pontons à deux piliers et rampe en arc ; invention non canonique, recette métier v73."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v73 import construire_candidat,run
ROW={'origin': 'E09759', 'entrance_id': '109759', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+01_+12', 'plan_x': '-2452.970000000', 'plan_z': '3316.170000000', 'game_x': '381.029998779', 'game_y': '-0.020000000', 'game_z': '3098.169921875', 'angle_rad': '0.324631238', 'sx': '1.293333343', 'sy': '1.102137685', 'sz': '1.250862074', 'threshold_x': '378.987251434', 'threshold_z': '3104.239822998', 'outward_x': '-0.318959307', 'outward_z': '0.947768411', 'shell_width': '21.521066826', 'shell_depth': '12.808827637', 'ground_storey_height': '3.957776426', 'upper_storey_height': '3.427648200', 'storeys': '3', 'door_width': '2.922933355', 'door_height': '3.022061532', 'door_local_x': '0.000000000', 'door_local_z': '6.404413819', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=378
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
