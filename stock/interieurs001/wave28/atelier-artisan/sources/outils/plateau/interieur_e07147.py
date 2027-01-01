"""E07147 — Maison-atelier de préparation des pots fleuris à petites tiges ; invention non canonique, recette métier v28."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v28 import construire_candidat,run
ROW={'origin': 'E07147', 'entrance_id': '107147', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+06_+10', 'plan_x': '-1076.990000000', 'plan_z': '2889.270000000', 'game_x': '1757.010009766', 'game_y': '0.509999990', 'game_z': '2671.270019531', 'angle_rad': '-0.442266433', 'sx': '0.839999976', 'sy': '1.094380021', 'sz': '0.911206891', 'threshold_x': '1759.006740417', 'threshold_z': '2675.486514587', 'outward_x': '0.427988929', 'outward_z': '0.903783977', 'shell_width': '13.977599607', 'shell_depth': '9.330758566', 'ground_storey_height': '4.190381101', 'upper_storey_height': '3.403521866', 'storeys': '2', 'door_width': '1.898399947', 'door_height': '3.000790018', 'door_local_x': '0.000000000', 'door_local_z': '4.665379283', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=242
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
