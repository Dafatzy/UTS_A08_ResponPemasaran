def select(frame):
    """Fitur pra-kampanye sesuai notebook."""
    return frame.drop(columns=['y','duration','campaign','day','month','contact'])

