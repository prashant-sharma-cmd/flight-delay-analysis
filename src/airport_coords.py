AIRPORT_COORDS = {
    # Top hubs & busiest airports
    'ATL': (33.6367, -84.4281),      # Hartsfield-Jackson Atlanta International
    'DFW': (32.8968, -97.0380),      # Dallas/Fort Worth International
    'ORD': (41.9786, -87.9048),      # Chicago O'Hare International
    'DEN': (39.8617, -104.6732),     # Denver International
    'LAX': (33.9425, -118.4081),     # Los Angeles International
    'CLT': (35.2140, -80.9431),      # Charlotte Douglas International
    'LAS': (36.0801, -115.1522),     # Harry Reid International (Las Vegas)
    'MCO': (28.4294, -81.3089),      # Orlando International
    'PHX': (33.4343, -112.0116),     # Phoenix Sky Harbor International
    'MIA': (25.7932, -80.2906),      # Miami International
    'SEA': (47.4490, -122.3093),     # Seattle-Tacoma International
    'FLL': (26.0726, -80.1527),      # Fort Lauderdale-Hollywood International
    'JFK': (40.6398, -73.7789),      # John F. Kennedy International (New York)
    'EWR': (40.6925, -74.1687),      # Newark Liberty International
    'SFO': (37.6188, -122.3750),     # San Francisco International
    'MSP': (44.8820, -93.2218),      # Minneapolis-Saint Paul International
    'DTW': (42.2124, -83.3534),      # Detroit Metropolitan Wayne County
    'BOS': (42.3643, -71.0052),      # Boston Logan International
    'PHL': (39.8719, -75.2411),      # Philadelphia International
    'BWI': (39.1754, -76.6683),      # Baltimore/Washington International
    'IAD': (38.9445, -77.4558),      # Washington Dulles International
    'MDW': (41.7860, -87.7524),      # Chicago Midway International
    'SLC': (40.7884, -111.9778),     # Salt Lake City International
    'DCA': (38.8521, -77.0377),      # Ronald Reagan Washington National
    'TPA': (27.9755, -82.5332),      # Tampa International
    'SAN': (32.7336, -117.1897),     # San Diego International
    'PDX': (45.5887, -122.5975),     # Portland International
    'HNL': (21.3187, -157.9218),     # Daniel K. Inouye International (Honolulu)
    'AUS': (30.1945, -97.6699),      # Austin-Bergstrom International
    'BNA': (36.1245, -86.6782),      # Nashville International
    'STL': (38.7487, -90.3700),      # St. Louis Lambert International
    'RDU': (35.8776, -78.7875),      # Raleigh-Durham International
    'MSY': (29.9844, -90.2580),      # Louis Armstrong New Orleans International
    'SJC': (37.3626, -121.9290),     # San Jose Mineta International
    'SNA': (33.6757, -117.8682),     # John Wayne Airport (Orange County)
    'IND': (39.7173, -86.2944),      # Indianapolis International
    'MKE': (42.9472, -87.8969),      # General Mitchell International (Milwaukee)
    'CLE': (41.4075, -81.8510),      # Cleveland Hopkins International
    'CMH': (39.9978, -82.8919),      # John Glenn Columbus International
    'PIT': (40.4915, -80.2329),      # Pittsburgh International
    'CVG': (39.0488, -84.6678),      # Cincinnati/Northern Kentucky International
    'SAT': (29.5337, -98.4698),      # San Antonio International
    'RSW': (26.5362, -81.7552),      # Southwest Florida International (Fort Myers)
    'JAX': (30.4941, -81.6879),      # Jacksonville International
    'BUR': (34.2006, -118.3585),     # Hollywood Burbank Airport
    'SMF': (38.6954, -121.5908),     # Sacramento International
    'OAK': (37.7213, -122.2210),     # Oakland International
    'ONT': (34.0560, -117.6012),     # Ontario International
    'OKC': (35.3931, -97.6007),      # Will Rogers World (Oklahoma City)
    'TUS': (32.1168, -110.9414),     # Tucson International
    'ABQ': (35.0402, -106.6092),     # Albuquerque International Sunport
    'MEM': (35.0424, -89.9767),      # Memphis International
    'ANC': (61.1743, -149.9981),     # Ted Stevens Anchorage International
    'ELP': (31.8073, -106.3778),     # El Paso International
    'TUL': (36.1984, -95.8881),      # Tulsa International
    'BOI': (43.5658, -116.2227),     # Boise Air Terminal
    'RIC': (37.5052, -77.3197),      # Richmond International
    'BUF': (42.9405, -78.7322),      # Buffalo Niagara International
    'SJU': (18.4394, -66.0018),      # Luis Muñoz Marín International (San Juan, PR)
    'PBI': (26.6832, -80.0956),      # Palm Beach International
}

print(f"Total airports in dict: {len(AIRPORT_COORDS)}")