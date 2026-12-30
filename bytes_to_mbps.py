def bytes_to_mbps(num_bytes, seconds):
    if isinstance(num_bytes, (int,float)) and isinstance(seconds, (int,float)):
        if seconds <= 0:
            raise ValueError(f"Seconds can not be <= 0")

        if num_bytes < 0:
            raise ValueError(f"Number of Bytes can not be < 0")
        
        #total data in Megabits
        total_data = (num_bytes * 8)/(1000*1000)
        return total_data/seconds
            
    else:
        raise TypeError(f"Expected an int or float, got {type(num_bytes).__name__} for bytes and got {type(seconds).__name__} for seconds")

#print(bytes_to_mbps(125000,1))
#print(bytes_to_mbps(0,5))
#print(bytes_to_mbps(1000000,2))
#print(bytes_to_mbps(100,0))
#print(bytes_to_mbps("100",1))