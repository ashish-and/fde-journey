def seconds_to_hms(seconds):
    """
    Convert seconds to hours, minutes, and seconds.

    Args:
        seconds (int): The total number of seconds.

    Returns:
        string: in hh:mm:ss format where hh is hours, mm is minutes, and ss is seconds.
    """
    if type(seconds) is not int:
            raise TypeError("Seconds must be an integer.")
    
    if seconds < 0:
        raise ValueError("Seconds cannot be negative.")
    
    
    hh = seconds // 3600
    mm = (seconds % 3600) // 60
    ss = seconds % 60
    return f"{hh:02}:{mm:02}:{ss:02}"

print(seconds_to_hms(3661))
print(seconds_to_hms(59))
print(seconds_to_hms(0))
print(seconds_to_hms(86399))
print(seconds_to_hms(90000))
try:
     print(seconds_to_hms(-100))
except  ValueError as e:
     print(e)
print(seconds_to_hms(-100))
print(seconds_to_hms("50000"))