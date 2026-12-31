"""E05033 — Petits pots d’eau bénis de cérémonie fictive ; invention non canonique, recette métier v6."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v6 import construire_candidat,run
ROW={'origin': 'E05033', 'entrance_id': '105033', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+09_+09', 'plan_x': '-339.900000000', 'plan_z': '2540.270000000', 'game_x': '2494.100097656', 'game_y': '0.939999998', 'game_z': '2322.270019531', 'angle_rad': '-2.519906396', 'sx': '1.338888936', 'sy': '0.938349426', 'sz': '1.037068990', 'threshold_x': '2497.192557068', 'threshold_z': '2317.953701782', 'outward_x': '0.582406743', 'outward_z': '-0.812897525', 'shell_width': '22.279111896', 'shell_depth': '10.619586456', 'ground_storey_height': '3.506611804', 'upper_storey_height': '2.918266714', 'storeys': '3', 'door_width': '3.025888995', 'door_height': '2.572954126', 'door_local_x': '0.000000000', 'door_local_z': '5.309793228', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=86
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
