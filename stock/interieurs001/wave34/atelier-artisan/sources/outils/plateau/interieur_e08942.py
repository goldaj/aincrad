"""E08942 — Maison-atelier de montage des petites maquettes de portail cintré ; invention non canonique, recette métier v34."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v34 import construire_candidat,run
ROW={'origin': 'E08942', 'entrance_id': '108942', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+19_+11', 'plan_x': '2090.250000000', 'plan_z': '3199.650000000', 'game_x': '4924.250000000', 'game_y': '0.119999997', 'game_z': '2981.649902344', 'angle_rad': '-0.512777732', 'sx': '0.887222220', 'sy': '1.047734261', 'sz': '1.225862079', 'threshold_x': '4927.329206238', 'threshold_z': '2987.119075928', 'outward_x': '0.490599611', 'outward_z': '0.871385117', 'shell_width': '14.763377734', 'shell_depth': '12.552827689', 'ground_storey_height': '3.762413730', 'upper_storey_height': '3.258453550', 'storeys': '3', 'door_width': '2.005122216', 'door_height': '2.872887342', 'door_local_x': '0.000000000', 'door_local_z': '6.276413844', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=304
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
