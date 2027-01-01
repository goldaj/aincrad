"""E09178 — Maison-atelier de présentation des petits bols de deux fruits ; invention non canonique, recette métier v37."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v37 import construire_candidat,run
ROW={'origin': 'E09178', 'entrance_id': '109178', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+06_+11', 'plan_x': '-1205.770000000', 'plan_z': '3233.290000000', 'game_x': '1628.229980469', 'game_y': '0.079999998', 'game_z': '3015.290039062', 'angle_rad': '0.533896216', 'sx': '1.267777751', 'sy': '1.013345003', 'sz': '1.260344860', 'threshold_x': '1624.946123352', 'threshold_z': '3020.844951172', 'outward_x': '-0.508891178', 'outward_z': '0.860830859', 'shell_width': '21.095821772', 'shell_depth': '12.905931366', 'ground_storey_height': '3.880098017', 'upper_storey_height': '3.151502960', 'storeys': '2', 'door_width': '2.865177717', 'door_height': '2.778591999', 'door_local_x': '0.000000000', 'door_local_z': '6.452965683', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=280
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
