"""E09508 — Maison-atelier de finition des étuis à fermeture cousue ; invention non canonique, recette métier v35."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v35 import construire_candidat,run
ROW={'origin': 'E09508', 'entrance_id': '109508', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+07_+11', 'plan_x': '-856.280000000', 'plan_z': '3279.770000000', 'game_x': '1977.719970703', 'game_y': '0.020000000', 'game_z': '3061.770019531', 'angle_rad': '-2.742261326', 'sx': '0.750555576', 'sy': '1.039953947', 'sz': '1.053448253', 'threshold_x': '1979.817036591', 'threshold_z': '3056.800730896', 'outward_x': '0.388802367', 'outward_z': '-0.921321182', 'shell_width': '12.489244782', 'shell_depth': '10.787310115', 'ground_storey_height': '3.886307900', 'upper_storey_height': '3.234256775', 'storeys': '3', 'door_width': '1.696255601', 'door_height': '2.851553723', 'door_local_x': '0.000000000', 'door_local_z': '5.393655057', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=244
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
