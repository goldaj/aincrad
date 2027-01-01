"""E07433 — Maison-atelier de paquets à corde latérale et double cachet ; invention non canonique, recette métier v67."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v67 import construire_candidat,run
ROW={'origin': 'E07433', 'entrance_id': '107433', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+09_+10', 'plan_x': '-295.940000000', 'plan_z': '2936.270000000', 'game_x': '2538.060058594', 'game_y': '0.449999988', 'game_z': '2718.270019531', 'angle_rad': '-2.776818860', 'sx': '1.107777826', 'sy': '0.968482316', 'sz': '1.189655160', 'threshold_x': '2540.232962036', 'threshold_z': '2712.579747925', 'outward_x': '0.356737980', 'outward_z': '-0.934204482', 'shell_width': '18.433423020', 'shell_depth': '12.182068843', 'ground_storey_height': '3.477819995', 'upper_storey_height': '3.011980001', 'storeys': '3', 'door_width': '2.503577886', 'door_height': '2.655578509', 'door_local_x': '0.000000000', 'door_local_z': '6.091034422', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=204
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
