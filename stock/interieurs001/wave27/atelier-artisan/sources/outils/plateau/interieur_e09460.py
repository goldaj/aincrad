"""E09460 — Maison-atelier de montage des caisses de petites coupelles ; invention non canonique, recette métier v27."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v27 import construire_candidat,run
ROW={'origin': 'E09460', 'entrance_id': '109460', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+21_+11', 'plan_x': '2560.960000000', 'plan_z': '3273.110000000', 'game_x': '5394.959960938', 'game_y': '0.029999999', 'game_z': '3055.110107422', 'angle_rad': '-2.577502254', 'sx': '1.396666643', 'sy': '1.061378479', 'sz': '1.158620689', 'threshold_x': '5398.131562805', 'threshold_z': '3050.097004395', 'outward_x': '0.534647357', 'outward_z': '-0.845075265', 'shell_width': '23.240532941', 'shell_depth': '11.864275851', 'ground_storey_height': '4.064018196', 'upper_storey_height': '3.300887070', 'storeys': '2', 'door_width': '3.156466613', 'door_height': '2.910299789', 'door_local_x': '0.000000000', 'door_local_z': '5.932137926', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=348
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
