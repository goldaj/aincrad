# E433 sélectif — parité matériaux native approfondie

33/33 surfaces et 4 257 propriétés de stockage de matériau identiques entre import source et 2 blocs natifs chargés dans un microhost vide. Les valeurs sont empreintes par type/nom de propriété sérialisable, textures image/format/mipmap/données si présentes, sous-matériau récursif; tout Object/RID non géré est rejeté. Ce n'est pas une simulation de shader ni une preuve GPU. Logs et fingerprint SHA dans material-parity.json.

LOD directe non prouvée pour les blocs sélectifs : appel exploratoire `RenderingServer.mesh_get_surface` Godot4.8 headless Linux du témoin a crashé sur malloc (`corrupted size vs prev_size`) après lecture de format; méthode abandonnée, aucune modification ni process utilisateur. Le bloc .scn complet bit-identique reste le fallback sûr. Les blocs sélectifs ne sont pas adoptés avant validation intégrale.
