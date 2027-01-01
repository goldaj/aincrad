"""E08208 — Maison-atelier de fabrication des treillages décoratifs à triangle ; invention non canonique, recette métier v48."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v48 import construire_candidat,run
ROW={'origin': 'E08208', 'entrance_id': '108208', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+07_+11', 'plan_x': '-984.770000000', 'plan_z': '3081.290000000', 'game_x': '1849.229980469', 'game_y': '0.269999981', 'game_z': '2863.290039062', 'angle_rad': '-0.032637655', 'sx': '0.783333361', 'sy': '1.002266645', 'sz': '0.958620678', 'threshold_x': '1849.390142155', 'threshold_z': '2868.195563049', 'outward_x': '0.032631861', 'outward_z': '0.999467439', 'shell_width': '13.034667127', 'shell_depth': '9.816275740', 'ground_storey_height': '3.837678985', 'upper_storey_height': '3.117049267', 'storeys': '2', 'door_width': '1.770333396', 'door_height': '2.748215142', 'door_local_x': '0.000000000', 'door_local_z': '4.908137870', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=247
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
