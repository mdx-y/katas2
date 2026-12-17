from datetime import datetime

def lengthen_date(date):

    date = date.replace('.' , ' ')

    dt = datetime.strptime(date, "%d %m %Y")
    weekdays = ['Monday' , 'Tuesday' , 'Wednesday', 'Thursday' , 'Friday', 'Saturday', 'Sunday']
    months = ['January' , 'February', 'March', 'April', 'May' , 'June', 'July','August','September','October','November','December']

    day = str(dt.day)
    dayname = weekdays[dt.weekday()]
    monthname = months[dt.month - 1]
    yearname = (dt.year)
    

    if day == "11" or day == "12" or day == "13":
        dayprefix = day + "th"
    elif day[-1] == "1":
        dayprefix = day + "st"
    elif day[-1] == "2":
        dayprefix = day + "nd"
    elif day[-1] == "3":
        dayprefix = day + "rd"
    else:
        dayprefix = day + "th"


    longdate = str(dayname) +" "+ dayprefix +" "+str(monthname) +" "+ str(yearname)
    print(longdate)



lengthen_date('21.12.1742')

    