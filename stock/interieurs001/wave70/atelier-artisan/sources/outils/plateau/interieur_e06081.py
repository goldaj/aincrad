"""E06081 — Maison-atelier de bourses à cordon en deux arcs et pièce centrale ; invention non canonique, recette métier v70."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v70 import construire_candidat,run
ROW={'origin': 'E06081', 'entrance_id': '106081', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+04_+09', 'plan_x': '-1759.360000000', 'plan_z': '2708.230000000', 'game_x': '1074.640014648', 'game_y': '0.729999959', 'game_z': '2490.229980469', 'angle_rad': '0.613657781', 'sx': '1.349999990', 'sy': '1.037472248', 'sz': '0.863793087', 'threshold_x': '1072.093196716', 'threshold_z': '2493.845681152', 'outward_x': '-0.575861714', 'outward_z': '0.817547115', 'shell_width': '22.463999834', 'shell_depth': '8.845241209', 'ground_storey_height': '3.725562843', 'upper_storey_height': '3.226538692', 'storeys': '3', 'door_width': '3.050999977', 'door_height': '2.844748904', 'door_local_x': '0.000000000', 'door_local_z': '4.422620605', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=166
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
