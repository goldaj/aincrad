"""E07159 — Maison-atelier de couture des pochettes à boucle de cordon double ; invention non canonique, recette métier v48."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v48 import construire_candidat,run
ROW={'origin': 'E07159', 'entrance_id': '107159', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+17_+10', 'plan_x': '1524.970000000', 'plan_z': '2891.410000000', 'game_x': '4358.970214844', 'game_y': '0.509999990', 'game_z': '2673.409912109', 'angle_rad': '2.781705782', 'sx': '1.228888938', 'sy': '1.075839996', 'sz': '0.923275884', 'threshold_x': '4357.305454254', 'threshold_z': '2668.985578003', 'outward_x': '-0.352168355', 'outward_z': '-0.935936670', 'shell_width': '20.448711925', 'shell_depth': '9.454345055', 'ground_storey_height': '4.119391346', 'upper_storey_height': '3.345862389', 'storeys': '2', 'door_width': '2.777288999', 'door_height': '2.949953270', 'door_local_x': '0.000000000', 'door_local_z': '4.727172528', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=177
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
