"""E06240 — Maison-atelier de glaçage de vases à double renflement ; invention non canonique, recette métier v31."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v31 import construire_candidat,run
ROW={'origin': 'E06240', 'entrance_id': '106240', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+05_+09', 'plan_x': '-1316.420000000', 'plan_z': '2734.710000000', 'game_x': '1517.579956055', 'game_y': '0.699999988', 'game_z': '2516.709960938', 'angle_rad': '-2.650806064', 'sx': '1.066666675', 'sy': '1.081077218', 'sz': '1.213793134', 'threshold_x': '1520.509029541', 'threshold_z': '2511.228898926', 'outward_x': '0.471319776', 'outward_z': '-0.881962396', 'shell_width': '17.749333478', 'shell_depth': '12.429241693', 'ground_storey_height': '3.882148290', 'upper_storey_height': '3.362150148', 'storeys': '3', 'door_width': '2.410666686', 'door_height': '2.964313732', 'door_local_x': '0.000000000', 'door_local_z': '6.214620846', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=98
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
