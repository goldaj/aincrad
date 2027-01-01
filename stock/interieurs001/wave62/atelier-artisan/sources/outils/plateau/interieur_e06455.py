"""E06455 — Maison-atelier de plats à pied large et double ligne ; invention non canonique, recette métier v62."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v62 import construire_candidat,run
ROW={'origin': 'E06455', 'entrance_id': '106455', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+07_+09', 'plan_x': '-894.710000000', 'plan_z': '2770.030000000', 'game_x': '1939.290039062', 'game_y': '0.659999967', 'game_z': '2552.030029297', 'angle_rad': '-2.756922082', 'sx': '0.812222239', 'sy': '1.128799558', 'sz': '1.079310394', 'threshold_x': '1941.363717499', 'threshold_z': '2546.907793579', 'outward_x': '0.375253803', 'outward_z': '-0.926922102', 'shell_width': '13.515378052', 'shell_depth': '11.052138437', 'ground_storey_height': '4.053519212', 'upper_storey_height': '3.510566624', 'storeys': '3', 'door_width': '1.835622259', 'door_height': '3.095168387', 'door_local_x': '0.000000000', 'door_local_z': '5.526069218', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=141
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
