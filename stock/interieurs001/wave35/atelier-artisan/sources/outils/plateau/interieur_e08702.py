"""E08702 — Maison-atelier de fabrication des jardinières à pied central ; invention non canonique, recette métier v35."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v35 import construire_candidat,run
ROW={'origin': 'E08702', 'entrance_id': '108702', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+08_+11', 'plan_x': '-743.410000000', 'plan_z': '3162.460000000', 'game_x': '2090.590087891', 'game_y': '0.170000002', 'game_z': '2944.459960938', 'angle_rad': '0.320791498', 'sx': '1.071666714', 'sy': '1.058422208', 'sz': '0.864655189', 'threshold_x': '2089.194165192', 'threshold_z': '2948.661155396', 'outward_x': '-0.315317780', 'outward_z': '0.948986142', 'shell_width': '17.832534125', 'shell_depth': '8.854069134', 'ground_storey_height': '4.052698634', 'upper_storey_height': '3.291693066', 'storeys': '2', 'door_width': '2.421966774', 'door_height': '2.902193694', 'door_local_x': '0.000000000', 'door_local_z': '4.427034567', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=256
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
