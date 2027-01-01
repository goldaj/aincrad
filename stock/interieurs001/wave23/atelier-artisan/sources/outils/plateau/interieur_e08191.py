"""E08191 — Maison-atelier de montage des jardinières à barre ; invention non canonique, recette métier v23."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v23 import construire_candidat,run
ROW={'origin': 'E08191', 'entrance_id': '108191', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+03_+11', 'plan_x': '-2014.020000000', 'plan_z': '3078.440000000', 'game_x': '819.979980469', 'game_y': '0.269999981', 'game_z': '2860.439941406', 'angle_rad': '0.039269911', 'sx': '0.726666639', 'sy': '1.044974089', 'sz': '1.128448251', 'threshold_x': '819.753150787', 'threshold_z': '2866.213142090', 'outward_x': '-0.039259818', 'outward_z': '0.999229036', 'shell_width': '12.091732873', 'shell_depth': '11.555310093', 'ground_storey_height': '3.752501952', 'upper_storey_height': '3.249869416', 'storeys': '3', 'door_width': '1.642266604', 'door_height': '2.865318951', 'door_local_x': '0.000000000', 'door_local_z': '5.777655047', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=230
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
