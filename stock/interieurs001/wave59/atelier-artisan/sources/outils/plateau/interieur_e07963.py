"""E07963 — Maison-atelier de pains ovales à deux petites boucles de pâte ; invention non canonique, recette métier v59."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v59 import construire_candidat,run
ROW={'origin': 'E07963', 'entrance_id': '107963', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+14_+11', 'plan_x': '802.490000000', 'plan_z': '3035.020000000', 'game_x': '3636.489990234', 'game_y': '0.321919978', 'game_z': '2817.020019531', 'angle_rad': '2.957809491', 'sx': '1.316666714', 'sy': '1.019034505', 'sz': '0.907758613', 'threshold_x': '3635.640617142', 'threshold_z': '2812.450566101', 'outward_x': '-0.182750324', 'outward_z': '-0.983159356', 'shell_width': '21.909334120', 'shell_depth': '9.295448198', 'ground_storey_height': '3.659352907', 'upper_storey_height': '3.169197310', 'storeys': '3', 'door_width': '2.975666774', 'door_height': '2.794192612', 'door_local_x': '0.000000000', 'door_local_z': '4.647724099', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=207
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
