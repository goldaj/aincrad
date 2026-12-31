"""E05350 — Cierges du soir ; invention non canonique, recette métier v2."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v2 import construire_candidat,run
ROW={'origin': 'E05350', 'entrance_id': '105350', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+06_+09', 'plan_x': '-1290.630000000', 'plan_z': '2589.550000000', 'game_x': '1543.369995117', 'game_y': '0.879999995', 'game_z': '2371.550048828', 'angle_rad': '-3.011565634', 'sx': '1.195000047', 'sy': '1.002274513', 'sz': '0.937068940', 'threshold_x': '1543.992081490', 'threshold_z': '2366.792756958', 'outward_x': '0.129660934', 'outward_z': '-0.991558391', 'shell_width': '19.884800789', 'shell_depth': '9.595585942', 'ground_storey_height': '3.837709111', 'upper_storey_height': '3.117073736', 'storeys': '2', 'door_width': '2.700700107', 'door_height': '2.748236715', 'door_local_x': '0.000000000', 'door_local_z': '4.797792971', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=15
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
