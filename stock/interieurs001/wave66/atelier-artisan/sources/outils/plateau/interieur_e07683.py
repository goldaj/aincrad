"""E07683 — Maison-atelier de paquets à corde croisée et cachet ovale ; invention non canonique, recette métier v66."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v66 import construire_candidat,run
ROW={'origin': 'E07683', 'entrance_id': '107683', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+15_+10', 'plan_x': '1168.530000000', 'plan_z': '2982.020000000', 'game_x': '4002.530029297', 'game_y': '0.393919975', 'game_z': '2764.020019531', 'angle_rad': '-0.153414447', 'sx': '0.692222208', 'sy': '0.990203619', 'sz': '1.143103445', 'threshold_x': '4003.424398422', 'threshold_z': '2769.803969727', 'outward_x': '0.152813362', 'outward_z': '0.988255067', 'shell_width': '11.518577545', 'shell_depth': '11.705379275', 'ground_storey_height': '3.555821196', 'upper_storey_height': '3.079533255', 'storeys': '3', 'door_width': '1.564422191', 'door_height': '2.715138323', 'door_local_x': '0.000000000', 'door_local_z': '5.852689638', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=163
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
