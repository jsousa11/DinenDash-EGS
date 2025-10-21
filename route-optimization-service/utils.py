import math

def haversine(coord1, coord2):
    """
    Calcula a distância entre dois pontos na Terra (em quilômetros) usando a fórmula de Haversine.
    """
    lat1, lon1 = coord1
    lat2, lon2 = coord2
    R = 6371  # Raio da Terra em km
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat/2) ** 2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon/2) ** 2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return R * c
