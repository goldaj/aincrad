"""E07902 — Atelier des pots à trois pousses grimpantes ; invention non canonique, recette métier v19."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v19 import construire_candidat,run
ROW={'origin': 'E07902', 'entrance_id': '107902', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+06_+10', 'plan_x': '-1111.000000000', 'plan_z': '3024.280000000', 'game_x': '1723.000000000', 'game_y': '0.340000004', 'game_z': '2806.280029297', 'angle_rad': '3.076317337', 'sx': '1.181666673', 'sy': '1.011100292', 'sz': '0.837068946', 'threshold_x': '1722.720442142', 'threshold_z': '2802.003363647', 'outward_x': '-0.065228971', 'outward_z': '-0.997870323', 'shell_width': '19.662933438', 'shell_depth': '8.571586008', 'ground_storey_height': '3.630861149', 'upper_storey_height': '3.144521909', 'storeys': '3', 'door_width': '2.670566681', 'door_height': '2.772437001', 'door_local_x': '0.000000000', 'door_local_z': '4.285793004', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=210
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
