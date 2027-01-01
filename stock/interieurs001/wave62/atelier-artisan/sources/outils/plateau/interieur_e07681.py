"""E07681 — Maison-atelier de paquets à corde enveloppante et cachet ; invention non canonique, recette métier v62."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v62 import construire_candidat,run
ROW={'origin': 'E07681', 'entrance_id': '107681', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+18_+10', 'plan_x': '1809.860000000', 'plan_z': '2981.720000000', 'game_x': '4643.859863281', 'game_y': '0.395119995', 'game_z': '2763.719970703', 'angle_rad': '0.396015199', 'sx': '0.938888891', 'sy': '0.944883466', 'sz': '0.994827580', 'threshold_x': '4641.895064392', 'threshold_z': '2768.419277344', 'outward_x': '-0.385745015', 'outward_z': '0.922605432', 'shell_width': '15.623111146', 'shell_depth': '10.187034422', 'ground_storey_height': '3.393076526', 'upper_storey_height': '2.938587579', 'storeys': '3', 'door_width': '2.121888894', 'door_height': '2.590870463', 'door_local_x': '0.000000000', 'door_local_z': '5.093517211', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=161
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
