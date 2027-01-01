"""E05491 — Maison-atelier de montage de tabourets à pied en trois branches ; invention non canonique, recette métier v66."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v66 import construire_candidat,run
ROW={'origin': 'E05491', 'entrance_id': '105491', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+06_+09', 'plan_x': '-1136.180000000', 'plan_z': '2612.240000000', 'game_x': '1697.819946289', 'game_y': '0.853039980', 'game_z': '2394.239990234', 'angle_rad': '-0.748571720', 'sx': '0.761111140', 'sy': '1.123744607', 'sz': '0.963793125', 'threshold_x': '1701.178414612', 'threshold_z': '2397.855397949', 'outward_x': '0.680593009', 'outward_z': '0.732661693', 'shell_width': '12.664889368', 'shell_depth': '9.869241596', 'ground_storey_height': '4.035366884', 'upper_storey_height': '3.494845728', 'storeys': '3', 'door_width': '1.720111176', 'door_height': '3.081307712', 'door_local_x': '0.000000000', 'door_local_z': '4.934620798', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=59
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
