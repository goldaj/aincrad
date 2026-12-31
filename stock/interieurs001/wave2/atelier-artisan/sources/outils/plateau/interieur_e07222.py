"""E07222 — Jarres de provision ; invention non canonique, recette métier v2."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v2 import construire_candidat,run
ROW={'origin': 'E07222', 'entrance_id': '107222', 'model': 'Rue3', 'bank': 'ville', 'role_hint': 'Poterie', 'roof': 'pale', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+08_+10', 'plan_x': '-726.590000000', 'plan_z': '2901.370000000', 'game_x': '2107.409912109', 'game_y': '0.496519983', 'game_z': '2683.370117188', 'angle_rad': '0.415213844', 'sx': '0.913333312', 'sy': '1.073543310', 'sz': '0.853448299', 'threshold_x': '2105.647256165', 'threshold_z': '2687.368483276', 'outward_x': '-0.403385613', 'outward_z': '0.915030080', 'shell_width': '15.197866310', 'shell_depth': '8.739310582', 'ground_storey_height': '4.138509461', 'upper_storey_height': '3.338719695', 'storeys': '3', 'door_width': '1.696973293', 'door_height': '2.865287095', 'door_local_x': '0.000000000', 'door_local_z': '4.369655291', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=176
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
