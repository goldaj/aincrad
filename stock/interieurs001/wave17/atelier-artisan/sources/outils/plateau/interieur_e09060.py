"""E09060 — Atelier des porte-outils domestiques à enroulement ; invention non canonique, recette métier v17."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v17 import construire_candidat,run
ROW={'origin': 'E09060', 'entrance_id': '109060', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+18_+11', 'plan_x': '1871.540000000', 'plan_z': '3216.200000000', 'game_x': '4705.540039062', 'game_y': '0.099999994', 'game_z': '2998.199951172', 'angle_rad': '0.463384884', 'sx': '1.207777824', 'sy': '1.088933587', 'sz': '1.108620711', 'threshold_x': '4703.002926788', 'threshold_z': '3003.277510071', 'outward_x': '-0.446978592', 'outward_z': '0.894544654', 'shell_width': '20.097422988', 'shell_depth': '11.352276083', 'ground_storey_height': '4.069344815', 'upper_storey_height': '3.386583456', 'storeys': '3', 'door_width': '2.729577882', 'door_height': '2.985855896', 'door_local_x': '0.000000000', 'door_local_z': '5.676138041', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=292
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
