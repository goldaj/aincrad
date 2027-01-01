"""E07971 — Maison-atelier de treillis à nervures courbes étagées ; invention non canonique, recette métier v66."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v66 import construire_candidat,run
ROW={'origin': 'E07971', 'entrance_id': '107971', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+14_+11', 'plan_x': '892.600000000', 'plan_z': '3037.600000000', 'game_x': '3726.600097656', 'game_y': '0.319999993', 'game_z': '2819.600097656', 'angle_rad': '2.927615292', 'sx': '1.170000054', 'sy': '0.987979591', 'sz': '0.996551741', 'threshold_x': '3725.516623764', 'threshold_z': '2814.614116516', 'outward_x': '-0.212348224', 'outward_z': '-0.977194061', 'shell_width': '19.468800895', 'shell_depth': '10.204689825', 'ground_storey_height': '3.547834711', 'upper_storey_height': '3.072616528', 'storeys': '3', 'door_width': '2.644200122', 'door_height': '2.709040038', 'door_local_x': '0.000000000', 'door_local_z': '5.102344912', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=204
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
