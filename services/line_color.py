from openpyxl.styles import PatternFill


def line_color(color: int):

    if color == 0: # Green
        fill = PatternFill(start_color='C4D79B', end_color='C4D79B', fill_type='solid')

    elif color == 1: # Blue
        fill = PatternFill(start_color='95B3D7', end_color='95B3D7', fill_type='solid')

    elif color == 2: # Orange
        fill = PatternFill(start_color='FABF8F', end_color='FABF8F', fill_type='solid')

    elif color == 3: # Purple
        fill = PatternFill(start_color='B1A0C7', end_color='B1A0C7', fill_type='solid')

    elif color == 4: # Burnt yellow
        fill = PatternFill(start_color='C4BD97', end_color='C4BD97', fill_type='solid')

    elif color == 5: # Red
        fill = PatternFill(start_color='DA9694', end_color='DA9694', fill_type='solid')
    
    elif color == 6: # Yellow
        fill = PatternFill(start_color='FFFF9F', end_color='FFFF9F', fill_type='solid')
        color = -1

    color += 1
    
    return fill, color