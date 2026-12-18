const etablissements = JSON.parse(document.getElementById('etablissements').textContent);



window.addEventListener('map:init', function(e) {
            const map = e.detail.map;
            const lc = map.layerscontrol;
            // Initialisation de la carte
            const etablissementsGeoJSON = L.geoJSON(JSON.parse(etablissements), {
                onEachFeature: function (feature, layer) {
                    const nom = feature.properties.nom;
                    layer.bindPopup(`<b>${nom}</b>`);
                }
            }).addTo(map);
            lc.addOverlay(etablissementsGeoJSON, 'Établissements');
            map.fitBounds(etablissementsGeoJSON.getBounds()); 
                
            
        })