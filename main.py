from xml.dom import minidom
from openpyxl import load_workbook

from services.company_data import *
from services.define_sku import *
from services.define_sequence import *
from services.line_color import *
from services.define_date import *


nfe_list = define_sequence()
sheet = load_workbook('data/models/model.xlsx')
seq = 0
row = 0
first_loop = True
color = 0


for nfe in nfe_list:

    xml = minidom.parse(open(f'data/input/{nfe}')) 
    enterprise, date, nfe, state = company_data(nfe)   
    
    if first_loop:
        row_data = 1
        first_loop = False

    else:
        row_data = row
    

    for itens in xml.getElementsByTagName('det'):
        qty_itens = int(itens.attributes['nItem'].value)

    if qty_itens >= 4:
        sheet['main'][f'A{row_data+1}'] = enterprise
        sheet['main'][f'A{row_data+2}'] = date
        sheet['main'][f'A{row_data+3}'] = nfe
        sheet['main'][f'A{row_data+4}'] = state

    elif qty_itens == 3:
        sheet['main'][f'A{row_data+1}'] = enterprise
        sheet['main'][f'A{row_data+2}'] = date
        sheet['main'][f'A{row_data+3}'] = nfe + ' - ' + state

    elif qty_itens == 2:
        sheet['main'][f'A{row_data+1}'] = enterprise + ' - ' + date
        sheet['main'][f'A{row_data+2}'] = nfe + ' - ' + state

    else:
        sheet['main'][f'A{row_data+1}'] = enterprise + ' - ' + date + ' - ' + nfe + ' - ' + state
    

    cod, qty, price, ipi = [], [], [], []
    products_value = 0
    total_value = 0

    det = xml.getElementsByTagName('det')

    for x in det:
        cod_xml = x.getElementsByTagName('cProd')[0].firstChild.data
        cod.append(int(cod_xml))
        qty.append(x.getElementsByTagName('qCom')[0].firstChild.data)
        price.append(x.getElementsByTagName('vUnCom')[0].firstChild.data)

    ipi_xml = xml.getElementsByTagName('IPI')   

    for y in ipi_xml:
        cst = y.getElementsByTagName('CST')[0].firstChild.data

        if int(cst) == 50:
            ipi_xml = y.getElementsByTagName('pIPI')[0].firstChild.data
            ipi.append(float(ipi_xml))
        else:
            ipi.append(0)

    first_line = seq + 2

    fill, color = line_color(color)

    for i in range(qty_itens):
        row = seq + 2        
                
        sheet['main'][f'B{row}'] = cod[i]
        sheet['main'][f'C{row}'] = define_sku(cod[i], enterprise)
        sheet['main'][f'G{row}'] = qty[i]    
        sheet['main'][f'J{row}'] = ipi[i]

        if state == 'SC':
            sheet['main'][f'H{row}'] = f'={price[i]}*{1 + (ipi[i]/100)}'
        else:
            sheet['main'][f'H{row}'] = f'={price[i]}*1.08*{1 + (ipi[i]/100)}'

        # Paint the entire line
        for cell in sheet['main'][row]:
            cell.fill = fill

        products_value = (float(price[i]) * int(qty[i])) + products_value        
        total_value = (float(price[i]) * (1 + (float(ipi[i])/100))) * int(qty[i]) + total_value
        
        seq = seq + 1

    sheet['main'][f'K{first_line}'] = products_value
    sheet['main'][f'L{first_line}'] = total_value

date = define_date()   

sheet.save(f'data/output/Entradas de Estoque - {date}.xlsx')

print('\n')
print(f'Entradas de Estoque feitas!')
print('\n')









    





# # PRÓXIMOS PASSOS

# # Criar função para fazer todos os xml ao mesmo tempo, em ordem crescente de data


   
