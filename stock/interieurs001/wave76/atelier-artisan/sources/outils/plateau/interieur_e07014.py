"""E07014 — Maison-atelier de bourses à rabat court et deux boutons décalés ; invention non canonique, recette métier v76."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v76 import construire_candidat,run
ROW={'origin': 'E07014', 'entrance_id': '107014', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+14_+10', 'plan_x': '958.720000000', 'plan_z': '2865.150000000', 'game_x': '3792.719970703', 'game_y': '0.539999962', 'game_z': '2647.149902344', 'angle_rad': '-0.089535391', 'sx': '1.124999968', 'sy': '1.149689198', 'sz': '1.234482709', 'threshold_x': '3793.285127945', 'threshold_z': '2653.445136108', 'outward_x': '0.089415811', 'outward_z': '0.995994384', 'shell_width': '18.719999475', 'shell_depth': '12.641102936', 'ground_storey_height': '4.128533908', 'upper_storey_height': '3.575533404', 'storeys': '3', 'door_width': '2.542499929', 'door_height': '3.152447780', 'door_local_x': '0.000000000', 'door_local_z': '6.320551468', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=129
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
