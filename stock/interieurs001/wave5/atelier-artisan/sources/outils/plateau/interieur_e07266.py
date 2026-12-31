"""E07266 — Nœuds de cordelettes décoratives ; invention non canonique, recette métier v5."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v5 import construire_candidat,run
ROW={'origin': 'E07266', 'entrance_id': '107266', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+04_+10', 'plan_x': '-1685.270000000', 'plan_z': '2910.090000000', 'game_x': '1148.729980469', 'game_y': '0.479999989', 'game_z': '2692.090087891', 'angle_rad': '0.670206435', 'sx': '1.173333353', 'sy': '1.048551083', 'sz': '1.039655150', 'threshold_x': '1145.423589478', 'threshold_z': '2696.261715088', 'outward_x': '-0.621147782', 'outward_z': '0.783693456', 'shell_width': '19.524266988', 'shell_depth': '10.646068732', 'ground_storey_height': '3.765346938', 'upper_storey_height': '3.260993867', 'storeys': '3', 'door_width': '2.651733377', 'door_height': '2.875127069', 'door_local_x': '0.000000000', 'door_local_z': '5.323034366', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=242
ROLE_INDEX=32
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
