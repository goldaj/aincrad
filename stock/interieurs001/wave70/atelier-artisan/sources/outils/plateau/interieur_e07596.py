"""E07596 — Maison-atelier de treillis à nervures en deux croix ; invention non canonique, recette métier v70."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v70 import construire_candidat,run
ROW={'origin': 'E07596', 'entrance_id': '107596', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+16_+10', 'plan_x': '1277.850000000', 'plan_z': '2966.170000000', 'game_x': '4111.850097656', 'game_y': '0.409999996', 'game_z': '2748.169921875', 'angle_rad': '-0.124267445', 'sx': '0.865555527', 'sy': '1.071684837', 'sz': '1.141379259', 'threshold_x': '4112.574431839', 'threshold_z': '2753.968720093', 'outward_x': '0.123947861', 'outward_z': '0.992288732', 'shell_width': '14.402843974', 'shell_depth': '11.687723607', 'ground_storey_height': '3.848420251', 'upper_storey_height': '3.332939844', 'storeys': '3', 'door_width': '1.956155492', 'door_height': '2.938559824', 'door_local_x': '0.000000000', 'door_local_z': '5.843861804', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=217
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
