from datetime import datetime


def define_date() -> str:
    month_num = datetime.now().month

    if month_num == 1:
        month = 'Jan'

    elif month_num == 2:
        month = 'Fev'

    elif month_num == 3:
        month = 'Mar'

    elif month_num == 4:
        month = 'Abr'

    elif month_num == 5:
        month = 'Mai'

    elif month_num == 6:
        month = 'Jun'

    elif month_num == 7:
        month = 'Jul'

    elif month_num == 8:
        month = 'Ago'

    elif month_num == 9:
        month = 'Set'

    elif month_num == 10:
        month = 'Out'

    elif month_num == 11:
        month = 'Nov'

    else:
        month = 'Dez'

    return month
