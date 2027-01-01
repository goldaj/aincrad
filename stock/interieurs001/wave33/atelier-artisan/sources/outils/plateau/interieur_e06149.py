"""E06149 — Maison-atelier de montage de petites soupières à poignée haute ; invention non canonique, recette métier v33."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v33 import construire_candidat,run
ROW={'origin': 'E06149', 'entrance_id': '106149', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+20_+09', 'plan_x': '2339.300000000', 'plan_z': '2719.550000000', 'game_x': '5173.299804688', 'game_y': '0.719999969', 'game_z': '2501.550048828', 'angle_rad': '-2.936341943', 'sx': '1.423888911', 'sy': '1.077272058', 'sz': '1.042241378', 'threshold_x': '5174.387405090', 'threshold_z': '2496.325781860', 'outward_x': '0.203812615', 'outward_z': '-0.979009917', 'shell_width': '23.693511474', 'shell_depth': '10.672551707', 'ground_storey_height': '4.025765679', 'upper_storey_height': '3.350316099', 'storeys': '3', 'door_width': '3.217988938', 'door_height': '2.953879982', 'door_local_x': '0.000000000', 'door_local_z': '5.336275854', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=115
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
