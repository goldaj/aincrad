"""E07469 — Maison-atelier de porte-registres à deux jambes en X ; invention non canonique, recette métier v74."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v74 import construire_candidat,run
ROW={'origin': 'E07469', 'entrance_id': '107469', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+04_+10', 'plan_x': '-1643.820000000', 'plan_z': '2942.650000000', 'game_x': '1190.180053711', 'game_y': '0.441399992', 'game_z': '2724.649902344', 'angle_rad': '-2.538755930', 'sx': '0.931666641', 'sy': '1.005831838', 'sz': '0.843965532', 'threshold_x': '1192.630039215', 'threshold_z': '2721.090477295', 'outward_x': '0.566981447', 'outward_z': '-0.823730562', 'shell_width': '15.502932912', 'shell_depth': '8.642207044', 'ground_storey_height': '3.611942129', 'upper_storey_height': '3.128137015', 'storeys': '3', 'door_width': '2.105566609', 'door_height': '2.757990899', 'door_local_x': '0.000000000', 'door_local_z': '4.321103522', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=154
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
