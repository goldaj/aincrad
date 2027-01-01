"""E08667 — Maison-atelier de petits treillages à deux triangles ; invention non canonique, recette métier v55."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v55 import construire_candidat,run
ROW={'origin': 'E08667', 'entrance_id': '108667', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+08_+11', 'plan_x': '-647.620000000', 'plan_z': '3157.340000000', 'game_x': '2186.379882812', 'game_y': '0.172639996', 'game_z': '2939.340087891', 'angle_rad': '0.411374101', 'sx': '0.951666670', 'sy': '1.076070786', 'sz': '1.237931044', 'threshold_x': '2183.845429230', 'threshold_z': '2945.149512329', 'outward_x': '-0.399869168', 'outward_z': '0.916572228', 'shell_width': '15.835733387', 'shell_depth': '12.676413889', 'ground_storey_height': '3.864170191', 'upper_storey_height': '3.346580143', 'storeys': '3', 'door_width': '2.150766674', 'door_height': '2.950586094', 'door_local_x': '0.000000000', 'door_local_z': '6.338206944', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=221
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
