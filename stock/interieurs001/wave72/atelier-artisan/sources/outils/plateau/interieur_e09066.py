"""E09066 — Maison-atelier de petits gâteaux à trois noix et point central ; invention non canonique, recette métier v72."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v72 import construire_candidat,run
ROW={'origin': 'E09066', 'entrance_id': '109066', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+08_+11', 'plan_x': '-606.560000000', 'plan_z': '3217.460000000', 'game_x': '2227.439941406', 'game_y': '0.099999994', 'game_z': '2999.459960938', 'angle_rad': '-2.806314904', 'sx': '1.289444448', 'sy': '1.075598001', 'sz': '0.853448285', 'threshold_x': '2228.877695465', 'threshold_z': '2995.333612671', 'outward_x': '0.329031467', 'outward_z': '-0.944318958', 'shell_width': '21.456355619', 'shell_depth': '8.739310442', 'ground_storey_height': '4.019509732', 'upper_storey_height': '3.345109785', 'storeys': '3', 'door_width': '2.914144453', 'door_height': '2.949289720', 'door_local_x': '0.000000000', 'door_local_z': '4.369655221', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=254
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
