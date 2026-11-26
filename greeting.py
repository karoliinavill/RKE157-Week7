def get_greeting(daytime):
    #teen ühe reaga if lause, mis tagastab erinevaid tervitusi sõltuvalt kellaajast
    return "Good morning" if daytime < 12 else "Good afternoon" if daytime < 18 else "Good evening"

    """ if daytime < 12:
            return "Good morning"
    elif daytime < 18:
            return "Good afternoon"
    else:
            return "Good evening" """