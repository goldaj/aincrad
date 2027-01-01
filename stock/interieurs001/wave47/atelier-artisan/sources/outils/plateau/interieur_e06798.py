"""E06798 — Maison-atelier de tressage des rubans à boucle verticale ; invention non canonique, recette métier v47."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v47 import construire_candidat,run
ROW={'origin': 'E06798', 'entrance_id': '106798', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+13_+10', 'plan_x': '543.540000000', 'plan_z': '2826.720000000', 'game_x': '3377.540039062', 'game_y': '0.585119963', 'game_z': '2608.719970703', 'angle_rad': '0.743859344', 'sx': '0.924444443', 'sy': '1.051000714', 'sz': '1.094827598', 'threshold_x': '3373.744359131', 'threshold_z': '2612.844851074', 'outward_x': '-0.677132887', 'outward_z': '0.735860756', 'shell_width': '15.382755524', 'shell_depth': '11.211034603', 'ground_storey_height': '3.774143565', 'upper_storey_height': '3.268612221', 'storeys': '3', 'door_width': '2.089244440', 'door_height': '2.881843959', 'door_local_x': '0.000000000', 'door_local_z': '5.605517302', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=129
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
