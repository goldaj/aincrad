"""E07375 — Maison-atelier de paquets à corde latérale et cachet double ovale ; invention non canonique, recette métier v74."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v74 import construire_candidat,run
ROW={'origin': 'E07375', 'entrance_id': '107375', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+16_+10', 'plan_x': '1468.720000000', 'plan_z': '2928.740000000', 'game_x': '4302.720214844', 'game_y': '0.459999979', 'game_z': '2710.739990234', 'angle_rad': '2.872986490', 'sx': '0.900000012', 'sy': '1.107022762', 'sz': '1.222413802', 'threshold_x': '4301.059216309', 'threshold_z': '2704.705659790', 'outward_x': '-0.265387839', 'outward_z': '-0.964141740', 'shell_width': '14.976000203', 'shell_depth': '12.517517333', 'ground_storey_height': '3.975318739', 'upper_storey_height': '3.442840791', 'storeys': '3', 'door_width': '2.034000028', 'door_height': '3.035456414', 'door_local_x': '0.000000000', 'door_local_z': '6.258758666', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=146
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
