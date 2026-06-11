import requests
import re
from datetime import date
from bs4 import BeautifulSoup
import tabulate
import json

def get_data():
    
    url = 'https://world-weather.info/'
    headers = {'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/134.0.0.0 Safari/537.36',
               'cookie': 'celsius=1'}
    request = requests.get(url,headers=headers)

    if request.ok :

        soup = BeautifulSoup(request.content,'html.parser')
        s1 = soup.find('div',id="resorts")

        cities = re.findall( r'">([\w\s]+)<\/a><span>' , str(s1))

        temp = re.findall( r'<span>(\+\d+|-\d+)<span' , str(s1))
        temps=[int(tem) for tem in temp]

        W_con = s1.find_all('span',class_='tooltip')
        condition = [con.get('title') for con in W_con]

        data = list(zip(cities,temps,condition))
        return data
    
    return False

def W_T():
    data = get_data()
    if data:
        date_ = date.today().strftime('%d/%m/%y')

        with open('outbut.txt','w',encoding='utf-8') as f :
            f.write('Temperatures in the most famous cities \n' )
            f.write(f'{date_}\n')
            f.write('='*32 + '\n')
            f.write(tabulate.tabulate(data , headers = ['City Name','Temperature','Weather condition'],tablefmt='presto'))

def W_J():
    data = get_data()
    if data:

        date_ = date.today().strftime('%d/%m/%y')
        cities = [{'City Name' :cities ,'Temperature': temps, 'Weather condition':condition} for cities , temps , condition in data]
        data_json ={'title':'Temperatures in the most famous cities','date':date_,'cities': cities}

        with open('outbut.json','w' , encoding='utf-8') as f :
            json.dump(data_json , f , ensure_ascii=False)


if __name__ == '__main__':
    W_T()
    W_J()