"""E09185 — Maison-atelier des sculpteurs de petits chats en bois ; invention non canonique, recette métier v22."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v22 import construire_candidat,run
ROW={'origin': 'E09185', 'entrance_id': '109185', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+01_+11', 'plan_x': '-2474.830000000', 'plan_z': '3233.870000000', 'game_x': '359.170013428', 'game_y': '0.079999998', 'game_z': '3015.870117188', 'angle_rad': '0.298974900', 'sx': '0.973888874', 'sy': '1.089825511', 'sz': '0.874137930', 'threshold_x': '357.851770935', 'threshold_z': '3020.147161560', 'outward_x': '-0.294540736', 'outward_z': '0.955638925', 'shell_width': '16.205510858', 'shell_depth': '8.951172400', 'ground_storey_height': '4.172941882', 'upper_storey_height': '3.389357339', 'storeys': '2', 'door_width': '2.200988855', 'door_height': '2.988301551', 'door_local_x': '0.000000000', 'door_local_z': '4.475586200', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=331
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
