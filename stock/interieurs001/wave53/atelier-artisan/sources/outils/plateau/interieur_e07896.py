"""E07896 — Maison-atelier de planches de semis à trois casiers ; invention non canonique, recette métier v53."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v53 import construire_candidat,run
ROW={'origin': 'E07896', 'entrance_id': '107896', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+18_+10', 'plan_x': '1821.710000000', 'plan_z': '3023.320000000', 'game_x': '4655.709960938', 'game_y': '0.340000004', 'game_z': '2805.320068359', 'angle_rad': '-2.755874912', 'sx': '0.857777799', 'sy': '1.050832152', 'sz': '0.900862048', 'threshold_x': '4657.445262909', 'threshold_z': '2801.046535034', 'outward_x': '0.376224242', 'outward_z': '-0.926528639', 'shell_width': '14.273422579', 'shell_depth': '9.224827373', 'ground_storey_height': '3.926959753', 'upper_storey_height': '3.268087994', 'storeys': '3', 'door_width': '1.938577826', 'door_height': '2.881381762', 'door_local_x': '0.000000000', 'door_local_z': '4.612413686', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=226
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
