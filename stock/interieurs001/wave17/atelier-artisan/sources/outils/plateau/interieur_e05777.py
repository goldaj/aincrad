"""E05777 — Atelier des petits porte-bol démontables ; invention non canonique, recette métier v17."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v17 import construire_candidat,run
ROW={'origin': 'E05777', 'entrance_id': '105777', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+02_+09', 'plan_x': '-2195.450000000', 'plan_z': '2658.960000000', 'game_x': '638.549987793', 'game_y': '0.789999962', 'game_z': '2440.959960938', 'angle_rad': '-2.778389658', 'sx': '0.708888906', 'sy': '1.006554604', 'sz': '1.202586234', 'threshold_x': '640.737471619', 'threshold_z': '2435.204395142', 'outward_x': '0.355270094', 'outward_z': '-0.934763692', 'shell_width': '11.795911403', 'shell_depth': '12.314483037', 'ground_storey_height': '3.854097577', 'upper_storey_height': '3.130384817', 'storeys': '2', 'door_width': '1.602088929', 'door_height': '2.759972723', 'door_local_x': '0.000000000', 'door_local_z': '6.157241519', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=76
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
