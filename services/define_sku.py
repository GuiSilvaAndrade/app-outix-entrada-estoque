from openpyxl import load_workbook

def define_sku(cod: str, empresa: str):
    sheet = load_workbook('data/models/model.xlsx')

    if empresa == "Brasfort":

        for i in range(150):
            row = i + 2

            if str(cod) == str(sheet['SKU'][f'B{row}'].value):
                return sheet['SKU'][f'A{row}'].value
        
        return "SKU NÃO ENCONTRADO"
            
    elif empresa == "Lotus":

        for i in range(0, 150):
            row = i + 2

            if str(cod) == str(sheet['SKU'][f'E{row}'].value):
                return sheet['SKU'][f'D{row}'].value

        return "SKU NÃO ENCONTRADO"
            
    elif empresa == "Fortte":  

        for i in range(0, 150):
            row = i + 2

            if str(cod) == str(sheet['SKU'][f'H{row}'].value):
                return sheet['SKU'][f'D{row}'].value
                
        return "SKU NÃO ENCONTRADO"

    
    