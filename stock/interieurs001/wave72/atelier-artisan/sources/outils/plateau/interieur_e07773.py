"""E07773 — Maison-atelier de porte-registres à pied circulaire et dossier double ; invention non canonique, recette métier v72."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v72 import construire_candidat,run
ROW={'origin': 'E07773', 'entrance_id': '107773', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+16_+10', 'plan_x': '1313.440000000', 'plan_z': '3001.340000000', 'game_x': '4147.439941406', 'game_y': '0.370000005', 'game_z': '2783.340087891', 'angle_rad': '2.932676752', 'sx': '1.081666714', 'sy': '0.950560868', 'sz': '1.125000002', 'threshold_x': '4146.245320282', 'threshold_z': '2777.705331421', 'outward_x': '-0.207399495', 'outward_z': '-0.978256331', 'shell_width': '17.998934123', 'shell_depth': '11.520000018', 'ground_storey_height': '3.413464076', 'upper_storey_height': '2.956244299', 'storeys': '3', 'door_width': '2.444566774', 'door_height': '2.606437899', 'door_local_x': '0.000000000', 'door_local_z': '5.760000009', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=167
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
