"""E07828 — Maison-atelier de rouleaux de toile à deux liens de tension ; invention non canonique, recette métier v77."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v77 import construire_candidat,run
ROW={'origin': 'E07828', 'entrance_id': '107828', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+14_+10', 'plan_x': '927.810000000', 'plan_z': '3010.580000000', 'game_x': '3761.810058594', 'game_y': '0.359999985', 'game_z': '2792.580078125', 'angle_rad': '-0.163013745', 'sx': '1.202777829', 'sy': '1.070227742', 'sz': '1.134482811', 'threshold_x': '3762.752744370', 'threshold_z': '2798.311624146', 'outward_x': '0.162292730', 'outward_z': '0.986742656', 'shell_width': '20.014223068', 'shell_depth': '11.617103986', 'ground_storey_height': '3.843187822', 'upper_storey_height': '3.328408278', 'storeys': '3', 'door_width': '2.718277893', 'door_height': '2.934564469', 'door_local_x': '0.000000000', 'door_local_z': '5.808551993', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=167
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
