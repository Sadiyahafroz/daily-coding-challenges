def daylight_hours(latitude):
    latitude=round(latitude / 15) * 15
    if latitude==-90:
        daylight_hours=24
    elif latitude==-75:
        daylight_hours=23
    elif latitude==-60:
        daylight_hours=21
    elif latitude==-45:
        daylight_hours=15
    elif latitude==-30:
        daylight_hours=13
    elif latitude==-15:
        daylight_hours=12
    elif latitude==-0:
        daylight_hours=12
    elif latitude==15:
        daylight_hours=11
    elif latitude==30:
        daylight_hours=10
    elif latitude==45:
        daylight_hours=9
    elif latitude==60:
        daylight_hours=6
    elif latitude==75:
        daylight_hours=2
    elif latitude==90:
        daylight_hours=0



    return daylight_hours
