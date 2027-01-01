"""E07921 — Maison-atelier de montage des porte-notes à pince ; invention non canonique, recette métier v25."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v25 import construire_candidat,run
ROW={'origin': 'E07921', 'entrance_id': '107921', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+03_+10', 'plan_x': '-1833.410000000', 'plan_z': '3027.470000000', 'game_x': '1000.590026855', 'game_y': '0.332120001', 'game_z': '2809.469970703', 'angle_rad': '0.598647914', 'sx': '1.179444426', 'sy': '1.022759795', 'sz': '1.211206842', 'threshold_x': '997.095388184', 'threshold_z': '2814.592919312', 'outward_x': '-0.563526033', 'outward_z': '0.826098305', 'shell_width': '19.625955248', 'shell_depth': '12.402758063', 'ground_storey_height': '3.916147256', 'upper_storey_height': '3.180782963', 'storeys': '2', 'door_width': '2.665544403', 'door_height': '2.804407358', 'door_local_x': '0.000000000', 'door_local_z': '6.201379031', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=218
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
