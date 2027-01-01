"""E05929 — Maison-atelier de gobelets à bourrelet ondulé ; invention non canonique, recette métier v51."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v51 import construire_candidat,run
ROW={'origin': 'E05929', 'entrance_id': '105929', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+07_+09', 'plan_x': '-954.340000000', 'plan_z': '2683.700000000', 'game_x': '1879.660034180', 'game_y': '0.767199993', 'game_z': '2465.699951172', 'angle_rad': '-0.680154837', 'sx': '1.245555551', 'sy': '1.061353207', 'sz': '1.023275879', 'threshold_x': '1882.955019836', 'threshold_z': '2469.773278809', 'outward_x': '0.628913414', 'outward_z': '0.777475349', 'shell_width': '20.726044363', 'shell_depth': '10.478345006', 'ground_storey_height': '4.063921428', 'upper_storey_height': '3.300808473', 'storeys': '2', 'door_width': '2.814955545', 'door_height': '2.910230493', 'door_local_x': '0.000000000', 'door_local_z': '5.239172503', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=78
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
