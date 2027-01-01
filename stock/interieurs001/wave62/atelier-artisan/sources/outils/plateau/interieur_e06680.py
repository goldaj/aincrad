"""E06680 — Maison-atelier de bobines à une bande large et petits nœuds ; invention non canonique, recette métier v62."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v62 import construire_candidat,run
ROW={'origin': 'E06680', 'entrance_id': '106680', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+08_+10', 'plan_x': '-719.800000000', 'plan_z': '2807.070000000', 'game_x': '2114.199951172', 'game_y': '0.610000014', 'game_z': '2589.070068359', 'angle_rad': '0.440521068', 'sx': '0.703888910', 'sy': '1.071596026', 'sz': '1.237931047', 'threshold_x': '2111.497270813', 'threshold_z': '2594.803164062', 'outward_x': '-0.426410845', 'outward_z': '0.904529597', 'shell_width': '11.712711456', 'shell_depth': '12.676413919', 'ground_storey_height': '4.004554351', 'upper_storey_height': '3.332663642', 'storeys': '3', 'door_width': '1.590788936', 'door_height': '2.938316304', 'door_local_x': '0.000000000', 'door_local_z': '6.338206960', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=205
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
