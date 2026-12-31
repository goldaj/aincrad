"""E08583 — Guirlandes de papier ; invention non canonique, recette métier v3."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v3 import construire_candidat,run
ROW={'origin': 'E08583', 'entrance_id': '108583', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+03_+11', 'plan_x': '-1861.890000000', 'plan_z': '3144.150000000', 'game_x': '972.109985352', 'game_y': '0.195400000', 'game_z': '2926.149902344', 'angle_rad': '0.607723664', 'sx': '1.038888897', 'sy': '1.084819913', 'sz': '1.196551702', 'threshold_x': '968.611841431', 'threshold_z': '2931.179324646', 'outward_x': '-0.571000183', 'outward_z': '0.820949932', 'shell_width': '17.287111239', 'shell_depth': '12.252689433', 'ground_storey_height': '4.153775447', 'upper_storey_height': '3.373789929', 'storeys': '2', 'door_width': '2.347888906', 'door_height': '2.974576201', 'door_local_x': '0.000000000', 'door_local_z': '6.126344717', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=333
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
