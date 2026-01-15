# comet
comet_speed = 14 #km/s
comet_fly_time = 10 #s
comet_flight_time = 0
comet_rest = 127 #s
comet_rest_time = 0
comet_distance = 0
comet_status = "fly"
# dancer
dancer_speed = 16
dancer_fly_time = 11
dancer_flight_time = 0
dancer_rest = 162
dancer_rest_time = 0
dancer_distance = 0
dancer_status = "fly"
# global
time = 0
end_time = 1000
while time <= end_time:
    # Comet
    if comet_status == "fly": 
        if comet_flight_time < comet_fly_time:
            comet_distance += comet_speed
            comet_flight_time += 1
        elif comet_flight_time == comet_fly_time:
            comet_flight_time = 0
            comet_status = "rest"
    elif comet_status == "rest":
        if comet_rest_time < comet_rest:
            comet_rest_time += 1
        elif comet_rest_time == comet_rest:
            comet_rest_time = 0
            comet_status = "fly"
    # Dancer
    if dancer_status == "fly":
        if dancer_flight_time < dancer_fly_time:
            dancer_distance += dancer_speed
            dancer_flight_time += 1
        elif dancer_flight_time == dancer_fly_time:
            dancer_flight_time = 0
            dancer_status = "rest"
    elif dancer_status == "rest":
        if dancer_rest_time < dancer_rest:
            dancer_rest_time += 1
        elif dancer_rest_time == dancer_rest:
            dancer_rest_time = 0
            dancer_status = "fly"
    time += 1
print("Comet flew "+str(comet_distance)+" km and Dancer flew "+str(dancer_distance)+" km")
