"""E07214 — Maison-atelier de montage des carnets à trois marques de page ; invention non canonique, recette métier v46."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v46 import construire_candidat,run
ROW={'origin': 'E07214', 'entrance_id': '107214', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+18_+10', 'plan_x': '1975.020000000', 'plan_z': '2900.350000000', 'game_x': '4809.020019531', 'game_y': '0.500000000', 'game_z': '2682.350097656', 'angle_rad': '0.260752191', 'sx': '0.933333318', 'sy': '1.052285671', 'sz': '0.983620716', 'threshold_x': '4807.721665955', 'threshold_z': '2687.215995789', 'outward_x': '-0.257807389', 'outward_z': '0.966196331', 'shell_width': '15.530666417', 'shell_depth': '10.072276137', 'ground_storey_height': '4.029201835', 'upper_storey_height': '3.272608438', 'storeys': '2', 'door_width': '2.109333299', 'door_height': '2.885367311', 'door_local_x': '0.000000000', 'door_local_z': '5.036138068', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=168
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
