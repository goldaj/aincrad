"""E07112 — Maison-atelier de chevalets de notes à cadre arrondi ; invention non canonique, recette métier v54."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v54 import construire_candidat,run
ROW={'origin': 'E07112', 'entrance_id': '107112', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+16_+10', 'plan_x': '1481.510000000', 'plan_z': '2882.110000000', 'game_x': '4315.509765625', 'game_y': '0.519999981', 'game_z': '2664.110107422', 'angle_rad': '-0.346796914', 'sx': '0.960000015', 'sy': '1.083115697', 'sz': '0.938793115', 'threshold_x': '4317.143474274', 'threshold_z': '2668.630571899', 'outward_x': '0.339887162', 'outward_z': '0.940466223', 'shell_width': '15.974400242', 'shell_depth': '9.613241501', 'ground_storey_height': '3.889468468', 'upper_storey_height': '3.368489817', 'storeys': '3', 'door_width': '2.169600033', 'door_height': '2.969903241', 'door_local_x': '0.000000000', 'door_local_z': '4.806620751', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=185
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
